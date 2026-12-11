"""Studio remix API: Game DNA, World Recipe cards, rebuilds and versions.

A remix never calls the game designer model. It edits the saved typed design
through the Game DNA catalog (services/dna.py), then reuses the deterministic
construct -> route validation -> browser QA steps of the generator. Each
rebuild is saved as a new game row (a "version") linked by root_id.
"""
import asyncio
import json
import os
import random
import time
import uuid
from typing import Any, Optional

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from pydantic import BaseModel, Field, ValidationError

from auth import get_optional_user
from routes import platformer as gen
from services import dna, event_store, job_store
from services.orchestrator import get_artifacts_dir

router = APIRouter()
EDITABLE = ("platformer", "runner")
TERMINAL = ("READY", "READY_WITH_WARNINGS", "FAILED")


def _job(gid: str) -> dict:
    job = job_store.get_job(gid)
    if not job or job["prompt_version"] != "2.0":
        raise HTTPException(404, "Game not found")
    return job


def _read(gid: str, name: str) -> Optional[Any]:
    path = get_artifacts_dir() / gid / name
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def _artifacts(job: dict) -> dict:
    out = {}
    for name in job["artifact_paths"]:
        if name.endswith(".json") and "/" not in name and "\\" not in name:
            value = _read(job["game_id"], name)
            if value is not None:
                out[name] = value
    return out


def _genre_design(job: dict) -> tuple[str, Optional[dict]]:
    spec = json.loads(job["spec_json"]) if job.get("spec_json") else {}
    design = _read(job["game_id"], "final_design.json") or _read(job["game_id"], "game_design.json")
    # A failed build may have no runtime spec; never assume platformer then.
    intent = _read(job["game_id"], "game_intent.json") or {}
    genre = spec.get("genre") or intent.get("genre")
    if not genre:
        genre = "adventure" if isinstance(design, dict) and ("areas" in design or "quests" in design) else "runner" if isinstance(design, dict) and "obstacles" in design else "platformer"
    return genre, design


def _uses_model(job: dict) -> bool:
    return "fixture" not in (job.get("model_id") or "fixture").lower()


@router.get("/games/{gid}/dna")
async def game_dna(gid: str):
    job = _job(gid)
    genre, design = _genre_design(job)
    artifacts = _artifacts(job)
    spec = json.loads(job["spec_json"]) if job.get("spec_json") else None
    result = {"game_id": gid, "genre": genre, "editable": False, "controls": [], "cards": [], "refinements": [],
              "recipe_source": None, "playtest": dna.playtest(artifacts, spec),
              "version": job.get("version") or 1, "root_id": job.get("root_id") or gid, "parent_id": job.get("parent_id"),
              "remix_note": job.get("remix_note")}
    if not design or genre not in EDITABLE:
        result["message"] = ("Remixing top-down adventures is coming next. You can still play, recheck and publish this game."
                             if genre == "adventure" else "The design is not ready yet.")
        return result
    ctrls = dna.controls(genre, design)
    recipe = _read(gid, "world_recipe.json")
    if not recipe or recipe.get("design_hash") != dna.design_hash(design):
        recipe = await asyncio.to_thread(dna.build_recipe, genre, design, _uses_model(job) and job["status"] in TERMINAL)
        if job["status"] in TERMINAL:
            gen.save(gid, "world_recipe.json", recipe)
            paths = list(job["artifact_paths"])
            if "world_recipe.json" not in paths:
                paths.append("world_recipe.json")
                job_store.update_job(gid, artifact_paths=paths)
    result.update(editable=job["status"] in TERMINAL, controls=[c.model_dump() for c in ctrls], cards=recipe["cards"],
                  recipe_source=recipe["source"], refinements=dna.refinements(genre, ctrls))
    return result


class Remix(BaseModel):
    changes: dict[str, Any] = Field(default_factory=dict)
    note: str = Field(default="", max_length=120)
    reroll: bool = False


def _validated(genre: str, design: dict, changes: dict, prompt: str, seed: int):
    try:
        new = dna.apply_changes(genre, design, changes)
    except dna.DnaError as exc:
        raise HTTPException(422, str(exc))
    try:
        if genre == "platformer":
            gen.construct(new, prompt, seed)
        else:
            from services.runner import construct as runner_construct
            runner_construct(new, prompt, seed)
    except (ValueError, ValidationError) as exc:
        message = exc.errors(include_url=False)[0]["msg"] if isinstance(exc, ValidationError) else str(exc)
        raise HTTPException(422, f"That combination can't be built yet: {message[:200]}")
    return new


@router.post("/games/{gid}/remix", status_code=202)
async def remix(gid: str, body: Remix, background: BackgroundTasks, user=Depends(get_optional_user)):
    parent = _job(gid)
    if parent["status"] not in TERMINAL:
        raise HTTPException(409, "Wait for this version to finish building before remixing it.")
    genre, design = _genre_design(parent)
    if not design or genre not in EDITABLE:
        raise HTTPException(422, "Remixing is available for platformers and runners. Top-down adventures are coming next.")
    if not body.changes and not body.reroll:
        raise HTTPException(422, "Change at least one setting, or reroll the layout.")
    spec = json.loads(parent["spec_json"]) if parent.get("spec_json") else {}
    seed = random.randint(0, 2**32 - 1) if body.reroll else int(spec.get("seed", 0))
    new_design = _validated(genre, design, body.changes, parent["prompt"], seed)

    owner = user["id"] if user else None
    same_owner = owner is not None and owner == parent.get("user_id") or owner is None and parent.get("user_id") is None
    root = (parent.get("root_id") or gid) if same_owner else None
    new_gid = str(uuid.uuid4())
    job_store.create_job(new_gid, parent["prompt"], prompt_version="2.0", user_id=owner)
    if root:
        with job_store.get_connection() as conn:
            version = 1 + conn.execute("SELECT COALESCE(MAX(version), 1) FROM games WHERE root_id = ? OR game_id = ?", (root, root)).fetchone()[0]
        if not parent.get("root_id"):
            job_store.update_job(gid, root_id=root)
    else:
        root, version = new_gid, 1
    note = body.note.strip() or ("Rerolled layout" if body.reroll and not body.changes else _describe(genre, design, body.changes))
    job_store.update_job(new_gid, parent_id=gid, root_id=root, version=version, remix_note=note[:120],
                         title=parent.get("title"), model_id=f"remix · {parent.get('model_id') or 'fixture'}")
    event_store.add_event(new_gid, stage="QUEUED", result="START", detail=f"Remix of v{parent.get('version') or 1}: {note}")
    background.add_task(run_remix, new_gid, gid, genre, new_design.model_dump(), seed, parent["prompt"], body.changes, note)
    return {"game_id": new_gid, "version": version, "status": "QUEUED", "note": note}


def _describe(genre: str, design: dict, changes: dict) -> str:
    labels = {c.id: c for c in dna.controls(genre, design)}
    parts = []
    for key, value in changes.items():
        ctrl = labels.get(key)
        if not ctrl:
            continue
        shown = dna._label(ctrl.model_copy(update={"value": value}))
        parts.append(f"{ctrl.label} {shown.lower()}" if ctrl.type != "toggle" else f"{ctrl.label} {shown}")
    return ", ".join(parts)[:120] or "Remix"


async def run_remix(gid: str, parent_gid: str, genre: str, design_data: dict, seed: int, prompt: str, changes: dict, note: str):
    async with gen._worker:
        started = time.monotonic()
        artifacts: list[str] = []

        def stage(name, detail, result="SUCCESS"):
            job_store.update_job(gid, status=name, stage=name)
            event_store.add_event(gid, stage=name, result=result, detail=detail,
                                  rationale=f"Elapsed {time.monotonic()-started:.2f}s; deterministic service (no model call)")

        def artifact(name, value):
            gen.save(gid, name, value)
            if name not in artifacts:
                artifacts.append(name)
            job_store.update_job(gid, artifact_paths=artifacts)

        try:
            artifact("remix.json", {"parent": parent_gid, "changes": changes, "note": note, "seed": seed,
                                    "scope": "Edited through the Game DNA catalog; the designer model was not called."})
            artifact("provider.json", {"provider": "remix", "model": None, "live": False})
            stage("DESIGNING", f"Applying your changes: {note}")
            for name in ("game_design.json", "final_design.json"):
                artifact(name, design_data)
            url = os.getenv("AETHER_FRONTEND_URL", "http://localhost:5173").rstrip("/") + f"/studio/play/{gid}"
            if genre == "platformer":
                report = await _build_platformer(gid, design_data, seed, prompt, url, stage, artifact)
            else:
                report = await _build_runner(gid, design_data, seed, prompt, url, stage, artifact)
            final = "FAILED" if report["overall"] == "FAIL" else "READY" if report["overall"] == "PASS" else "READY_WITH_WARNINGS"
            stage(final, "Browser checks passed" if report["overall"] == "PASS" else
                  "Runtime QA failed; evidence recorded." if final == "FAILED" else "Specification ready; browser QA unavailable.")
            artifact("outcome.json", {"status": final, "elapsed_seconds": round(time.monotonic() - started, 2)})
        except Exception as exc:
            detail = str(exc)[:400] if isinstance(exc, ValueError) else f"Remix failed: {type(exc).__name__}"
            event_store.add_event(gid, stage="FAILED", result="FAILED", detail=detail)
            job_store.update_job(gid, status="FAILED", stage="FAILED", error_code="REMIX_FAILED")


def _qa_summary(report: dict) -> dict:
    return {"passed": sum(c["passed"] for c in report["checks"]), "failed": sum(not c["passed"] for c in report["checks"]),
            "critical_failed": [c["id"] for c in report["checks"] if not c["passed"] and c.get("critical", True)]}


async def _build_platformer(gid, data, seed, prompt, url, stage, artifact):
    from pathlib import Path
    from schemas.platformer import GameDesign
    from services.capabilities import requirement_evidence
    design = GameDesign.model_validate(data)
    ir = gen.construct(design, prompt, seed)
    stage("VALIDATING_SPEC", "Checking jump trajectories, landing margins and objective consistency")
    validation = gen.validate_route(ir)
    repairs = []
    for attempt in range(2):
        if validation["overall"] == "PASS":
            break
        for section in [*design.sections, *(s for level in design.levels for s in level.sections)]:
            section.gap = max(1, section.gap - 1)
            section.elevation = min(section.elevation, 1)
        stage("REPAIRING", "Reducing unreachable gaps and rises; rebuilding from the same seed")
        ir = gen.construct(design, prompt, ir.seed)
        validation = gen.validate_route(ir)
        repairs.append({"attempt": attempt + 1, "category": "level_layout"})
    artifact("repair_report.json", {"attempts": repairs, "maximum": 2})
    artifact("final_design.json", design.model_dump())
    artifact("validation.json", validation)
    if validation["overall"] != "PASS":
        raise ValueError("Some jumps are still out of reach after layout repair. Try shorter jump distance or a different layout.")
    public = Path(gen.__file__).resolve().parents[2] / "aether-frontend/public"
    manifest = json.loads((public / "assets/registry.json").read_text())
    asset_validation = gen.validate_assets(manifest, public)
    artifact("asset_validation.json", asset_validation)
    if asset_validation["overall"] != "PASS":
        raise ValueError("Registered artwork is missing or has an invalid checksum. Inspect asset_validation.json.")
    artifact("game_ir_v2.json", ir.model_dump())
    job_store.update_job(gid, spec_json=ir.model_dump_json(), game_url=url, limitations=design.unsupported)
    artifact("build_manifest.json", {"runtime": "Phaser 3 Arcade", "genre": ir.genre, "seed": ir.seed, "game_url": url,
                                     "level_count": len(ir.levels) or 1, "topology": design.topology, "source": "remix"})
    stage("BUILDING", "Runtime specification and asset dependencies persisted")
    stage("TESTING", "Running real Chromium gameplay checks", "START")
    report = await asyncio.to_thread(gen.browser_report, url, get_artifacts_dir() / gid, "boss" if ir.boss else "platformer")
    artifact("qa_report.json", report)
    coverage = requirement_evidence(ir, prompt, design.unsupported, report)
    artifact("requirement_report.json", {**coverage, "scope": "Advisory for remixes: your edits may intentionally differ from the original prompt."})
    job_store.update_job(gid, latest_qa_json=json.dumps(report), qa_summary=_qa_summary(report))
    return report


async def _build_runner(gid, data, seed, prompt, url, stage, artifact):
    from schemas.runner import RunnerDesign, RunnerIR
    from services.runner import construct as runner_construct
    design = RunnerDesign.model_validate(data)
    ir = runner_construct(design, prompt, seed)
    stage("VALIDATING_SPEC", "Checking typed movement bounds, scoring and obstacle configuration")
    RunnerIR.model_validate(ir.model_dump())
    artifact("validation.json", {"overall": "PASS", "checks": [{"id": "typed_runner_configuration", "passed": True}]})
    artifact("game_ir_v2.json", ir.model_dump())
    job_store.update_job(gid, spec_json=ir.model_dump_json(), game_url=url, limitations=design.unsupported)
    stage("BUILDING", "Registered canvas runtime and bounded procedural stream ready")
    stage("TESTING", "Running Chromium arcade checks", "START")
    report = await asyncio.to_thread(gen.browser_report, url, get_artifacts_dir() / gid, "runner")
    artifact("qa_report.json", report)
    job_store.update_job(gid, latest_qa_json=json.dumps(report), qa_summary=_qa_summary(report))
    return report


class Refine(BaseModel):
    text: str = Field(min_length=3, max_length=500)


@router.post("/games/{gid}/refine")
async def refine(gid: str, body: Refine):
    """Translate free text into catalog changes. Nothing is rebuilt until the creator applies them."""
    job = _job(gid)
    genre, design = _genre_design(job)
    if not design or genre not in EDITABLE:
        raise HTTPException(422, "Remixing is available for platformers and runners. Top-down adventures are coming next.")
    return await asyncio.to_thread(dna.interpret_refinement, genre, design, body.text)


@router.get("/games/{gid}/versions")
async def versions(gid: str):
    job = _job(gid)
    root = job.get("root_id") or gid
    from routes.games import qa_passed
    with job_store.get_connection() as conn:
        rows = conn.execute("SELECT * FROM games WHERE (root_id = ? OR game_id = ?) AND prompt_version = '2.0' "
                            "ORDER BY version ASC, created_at ASC", (root, root)).fetchall()
    out = []
    for row in rows:
        item = dict(row)
        spec = json.loads(item["spec_json"]) if item.get("spec_json") else {}
        out.append({"game_id": item["game_id"], "version": item.get("version") or 1, "note": item.get("remix_note") or "Initial generation",
                    "status": item["status"], "created_at": item["created_at"], "parent_id": item.get("parent_id"),
                    "title": spec.get("title"), "theme": spec.get("theme"), "qa_passed": qa_passed(item)})
    return {"root_id": root, "current": gid, "versions": out}
