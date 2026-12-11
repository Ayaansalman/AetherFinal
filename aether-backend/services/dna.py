"""Game DNA: the editable, engine-backed knobs of a generated game.

The catalog below is the ONLY set of things a creator can change after
generation. Every control maps to fields of the typed design contracts
(GameDesign / RunnerDesign), so an edit can always be rebuilt by the existing
deterministic construct + validate + browser-QA pipeline. Nothing here asks a
model to write game code.

A language model is used for one optional job: grouping these controls into
"World Recipe" cards that suit the particular game (titles, summaries, tags).
Its output is validated against the catalog; unknown controls are dropped and
anything it forgets is kept in a final card, so the model can never invent a
mechanic the engine does not support. Without a configured model the same
cards are produced by deterministic rules.
"""
from __future__ import annotations

import hashlib
import json
import re
from copy import deepcopy
from typing import Any, Callable, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from schemas.platformer import GameDesign
from schemas.runner import RunnerDesign, PROFILES

ControlType = Literal["slider", "toggle", "choice", "asset", "multi"]
CARD_ICONS = ("setting", "traversal", "hazards", "rewards", "mood", "enemies", "progression", "style")


class Option(BaseModel):
    value: Any
    label: str
    hint: str = ""


class Control(BaseModel):
    id: str
    label: str
    type: ControlType
    options: list[Option] = Field(default_factory=list)
    help: str = ""
    value: Any = None


class Card(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(pattern=r"^[a-z][a-z0-9_]{0,30}$")
    title: str = Field(min_length=1, max_length=40)
    icon: Literal["setting", "traversal", "hazards", "rewards", "mood", "enemies", "progression", "style"] = "setting"
    summary: str = Field(default="", max_length=220)
    tags: list[str] = Field(default_factory=list, max_length=5)
    controls: list[str] = Field(default_factory=list, max_length=12)


class CardSet(BaseModel):
    model_config = ConfigDict(extra="ignore")
    cards: list[Card] = Field(min_length=3, max_length=6)


class DnaError(ValueError):
    """A requested change is outside the catalog or breaks a design rule."""


def _opts(*pairs: tuple[Any, str]) -> list[Option]:
    return [Option(value=v, label=l) for v, l in pairs]


def _all_sections(d: dict) -> list[dict]:
    return [*d.get("sections", []), *(s for level in d.get("levels", []) for s in level.get("sections", []))]


def _section_groups(d: dict) -> list[list[dict]]:
    """Top-level sections plus each level's sections, so per-level patterns restart at index 0."""
    return [d.get("sections", []), *(level.get("sections", []) for level in d.get("levels", []))]


def _set_everywhere(d: dict, key: str, value: Any) -> None:
    """Set a campaign field and the same override on every explicit level."""
    d[key] = value
    for level in d.get("levels", []):
        if key in level and level[key] is not None or key in ("difficulty", "theme"):
            level[key] = value


# ---------------------------------------------------------------------------
# Platformer catalog
# ---------------------------------------------------------------------------
ENEMY_LEVELS = [(0, "None"), (1, "Few"), (2, "Some"), (3, "Many")]
ENEMY_EVERY = {1: 4, 2: 2, 3: 1}  # section i (i>0) gets an enemy when i % every == 1 % every


def _enemy_level(d: dict) -> int:
    sections = [s for s in _all_sections(d) if s]
    if not sections:
        return 0
    share = sum(bool(s.get("enemies")) for s in sections) / len(sections)
    return 0 if share == 0 else 1 if share <= 0.3 else 2 if share <= 0.6 else 3


def _set_enemy_level(d: dict, level: int) -> None:
    types = _enemy_types(d) or ["patrol"]
    for group in _section_groups(d):
        for i, s in enumerate(group):
            every = ENEMY_EVERY.get(level)
            s["enemies"] = bool(every) and i > 0 and (i % every == 1 % every)
    _set_enemy_types(d, types)


def _enemy_types(d: dict) -> list[str]:
    seen: list[str] = []
    for s in _all_sections(d):
        if s.get("enemies"):
            kind = s.get("encounter", "patrol")
            if kind not in seen:
                seen.append(kind)
    return seen


def _set_enemy_types(d: dict, types: list[str]) -> None:
    types = [t for t in types if t in ("patrol", "chase", "shooter", "turret", "ambusher")] or ["patrol"]
    for group in _section_groups(d):
        n = 0
        for s in group:
            if s.get("enemies"):
                s["encounter"] = types[n % len(types)]
                n += 1


def _gap(d: dict) -> int:
    gaps = [s.get("gap", 2) for s in _all_sections(d)]
    return round(sum(gaps) / len(gaps)) if gaps else 2


def _set_gap(d: dict, value: int) -> None:
    for s in _all_sections(d):
        s["gap"] = int(value)


def _spikes(d: dict) -> bool:
    return any(s.get("hazards") for s in _all_sections(d))


def _set_spikes(d: dict, on: bool) -> None:
    for group in _section_groups(d):
        for i, s in enumerate(group):
            s["hazards"] = bool(on) and i % 3 == 2


def _ability(name: str) -> tuple[Callable[[dict], bool], Callable[[dict, bool], None]]:
    def get(d: dict) -> bool:
        return name in d.get("abilities", [])

    def put(d: dict, on: bool) -> None:
        abilities = [a for a in d.get("abilities", []) if a != name]
        if on:
            abilities.append(name)
        d["abilities"] = sorted(abilities)
    return get, put


def _flag(key: str) -> tuple[Callable[[dict], Any], Callable[[dict, Any], None]]:
    return (lambda d: d.get(key)), (lambda d, v: _set_everywhere(d, key, v))


def _set_collectibles(d: dict, on: bool) -> None:
    d["collectibles_enabled"] = bool(on)
    if not on:
        _set_everywhere(d, "objective", "reach_exit")


def _set_objective(d: dict, value: str) -> None:
    _set_everywhere(d, "objective", value)
    if value == "collect_and_exit":
        d["collectibles_enabled"] = True


def _set_levels(d: dict, count: int) -> None:
    count = max(1, min(3, int(count)))
    d["level_count"] = count
    levels = d.get("levels", [])
    if count == 1:
        d["levels"] = []
    elif levels:
        while len(levels) < count:
            clone = deepcopy(levels[-1])
            clone["title"] = f"{d.get('title', 'Stage')[:60]} · Stage {len(levels) + 1}"
            levels.append(clone)
        d["levels"] = levels[:count]


def _set_boss_slam(d: dict, on: bool) -> None:
    if d.get("boss"):
        d["boss"]["patterns"] = ["charge", "volley", "slam"] if on else ["charge", "volley"]


def _set_boss_health(d: dict, value: int) -> None:
    if d.get("boss"):
        d["boss"]["health"] = int(value)


PlatformerSpec = tuple[Control, Callable[[dict], Any], Callable[[dict, Any], None]]


def _platformer_catalog(d: dict) -> list[PlatformerSpec]:
    specs: list[PlatformerSpec] = [
        (Control(id="theme", label="Visual style", type="asset", help="Tile set, background and palette.",
                 options=_opts(("forest", "Forest"), ("industrial", "Industrial"), ("twilight", "Twilight"), ("ice", "Ice cavern"))),
         *_flag("theme")),
        (Control(id="difficulty", label="Difficulty", type="slider", help="Player health and per-stage challenge.",
                 options=_opts(("relaxed", "Relaxed"), ("balanced", "Balanced"), ("challenging", "Challenging"))),
         *_flag("difficulty")),
    ]
    if d.get("boss"):
        specs += [
            (Control(id="boss_health", label="Boss health", type="slider",
                     options=_opts((6, "Low"), (12, "Normal"), (20, "High"), (30, "Epic"))),
             lambda x: min((6, 12, 20, 30), key=lambda v: abs(v - x["boss"]["health"])), _set_boss_health),
            (Control(id="boss_slam", label="Slam attack", type="toggle", help="Adds a third telegraphed attack."),
             lambda x: "slam" in x["boss"]["patterns"], _set_boss_slam),
        ]
        return specs
    specs += [
        (Control(id="topology", label="Layout", type="choice", help="Overall shape of the route.",
                 options=_opts(("journey", "Journey"), ("ascent", "Tower climb"), ("terraces", "Terraces"), ("cavern", "Cavern"))),
         *_flag("topology")),
        (Control(id="level_count", label="Stages", type="slider", options=_opts((1, "1"), (2, "2"), (3, "3"))),
         lambda x: x.get("level_count", 1), _set_levels),
        (Control(id="double_jump", label="Double jump", type="toggle"), *_ability("double_jump")),
        (Control(id="dash", label="Dash", type="toggle", help="SHIFT for a short burst of speed."), *_ability("dash")),
        (Control(id="gap_size", label="Jump distance", type="slider", help="Width of the gaps on the main route.",
                 options=_opts((1, "Short"), (2, "Medium"), (3, "Long"))),
         _gap, _set_gap),
        (Control(id="moving_platforms", label="Moving platforms", type="toggle", help="Optional moving routes."),
         *_flag("moving_platforms")),
        (Control(id="slippery", label="Slippery ground", type="toggle"), *_flag("slippery")),
        (Control(id="enemy_density", label="Enemies", type="slider", options=_opts(*ENEMY_LEVELS)),
         _enemy_level, lambda x, v: _set_enemy_level(x, int(v))),
        (Control(id="enemy_types", label="Enemy types", type="multi", help="Cycled across sections that have enemies.",
                 options=_opts(("patrol", "Patroller"), ("chase", "Chaser"), ("shooter", "Shooter"), ("turret", "Turret"), ("ambusher", "Ambusher"))),
         _enemy_types, lambda x, v: _set_enemy_types(x, list(v))),
        (Control(id="player_attack", label="Player attack", type="choice",
                 options=_opts(("stomp", "Stomp"), ("projectile", "Projectile (F/X)"))),
         *_flag("player_attack")),
        (Control(id="spikes", label="Spikes", type="toggle"), _spikes, _set_spikes),
        (Control(id="falling_icicles", label="Falling icicles", type="toggle"), *_flag("falling_icicles")),
        (Control(id="timed_hazards", label="Timed machinery", type="toggle"), *_flag("timed_hazards")),
        (Control(id="collectibles_enabled", label="Collectibles", type="toggle"),
         lambda x: x.get("collectibles_enabled", True), _set_collectibles),
        (Control(id="collectible", label="Collectible", type="asset", options=_opts(("crystals", "Crystals"), ("relics", "Relics"))),
         *_flag("collectible")),
        (Control(id="objective", label="Goal", type="choice",
                 options=_opts(("reach_exit", "Reach the exit"), ("collect_and_exit", "Collect, then exit"))),
         lambda x: x.get("objective"), _set_objective),
        (Control(id="checkpoints", label="Checkpoints", type="toggle"), *_flag("checkpoints")),
        (Control(id="exit_style", label="Exit", type="choice", options=_opts(("shrine", "Shrine"), ("gate", "Gate"), ("beacon", "Beacon"))),
         *_flag("exit_style")),
        (Control(id="exit_indicator", label="Exit effect", type="choice",
                 options=_opts(("none", "None"), ("glow", "Glow"), ("pulse", "Pulse"), ("flash", "Flash"))),
         *_flag("exit_indicator")),
    ]
    return specs


# ---------------------------------------------------------------------------
# Runner catalog
# ---------------------------------------------------------------------------
TUNED_BY_DIFFICULTY = ("speed", "max_speed", "acceleration", "gap_height")


def _runner_difficulty(d: dict, value: str) -> None:
    d["difficulty"] = value
    for key in TUNED_BY_DIFFICULTY:
        d.pop(key, None)
    patterns = (d.get("challenge") or {}).get("patterns")
    d["challenge"] = {"patterns": patterns} if patterns else {}


def _runner_mode(d: dict, value: str) -> None:
    d["mode"] = value
    d["challenge"] = {k: v for k, v in (d.get("challenge") or {}).items() if k != "patterns"}
    d["scoring"] = "gaps" if value == "flap" else "distance"
    if value == "flap":
        d["exclusions"] = [e for e in d.get("exclusions", []) if e != "gap"]


def _runner_obstacles(d: dict, value: list[str]) -> None:
    chosen = [v for v in value if v in ("spike", "gap", "laser", "barrier")]
    if not chosen:
        raise DnaError("Keep at least one obstacle type")
    d["obstacles"] = chosen
    d["exclusions"] = [e for e in d.get("exclusions", []) if e not in chosen]


def _runner_catalog(d: dict) -> list[PlatformerSpec]:
    return [
        (Control(id="mode", label="Controls", type="choice", options=_opts(("ground", "Run and jump"), ("flap", "Flap and fly"))),
         lambda x: x.get("mode"), _runner_mode),
        (Control(id="theme", label="Visual style", type="asset",
                 options=_opts(("neon", "Neon city"), ("forest", "Forest"), ("factory", "Factory"), ("sky", "Sky"), ("ice", "Ice"))),
         lambda x: x.get("theme"), lambda x, v: x.__setitem__("theme", v)),
        (Control(id="player", label="Hero", type="asset", options=_opts(("robot", "Robot"), ("creature", "Creature"), ("bird", "Bird"), ("cube", "Cube"))),
         lambda x: x.get("player"), lambda x, v: x.__setitem__("player", v)),
        (Control(id="difficulty", label="Difficulty", type="slider",
                 options=_opts(("easy", "Easy"), ("medium", "Medium"), ("hard", "Hard"), ("extreme", "Extreme"))),
         lambda x: x.get("difficulty"), _runner_difficulty),
        (Control(id="progression", label="Speed-up", type="choice",
                 options=_opts(("stable", "Steady"), ("gradual", "Gradual"), ("surge", "Surges"))),
         lambda x: x.get("progression"), lambda x, v: x.__setitem__("progression", v)),
        (Control(id="obstacles", label="Obstacles", type="multi",
                 options=_opts(("spike", "Spikes"), ("gap", "Gaps"), ("laser", "Lasers"), ("barrier", "Barriers"))),
         lambda x: list(x.get("obstacles", [])), _runner_obstacles),
        (Control(id="endless", label="Endless run", type="toggle", help="Off adds a finish line."),
         lambda x: x.get("endless", True), lambda x, v: x.__setitem__("endless", bool(v))),
    ]


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------
def catalog(genre: str, design: dict) -> list[PlatformerSpec]:
    if genre == "platformer":
        return _platformer_catalog(design)
    if genre == "runner":
        return _runner_catalog(design)
    return []


def controls(genre: str, design: dict) -> list[Control]:
    out = []
    for control, get, _ in catalog(genre, design):
        out.append(control.model_copy(update={"value": get(design)}))
    return out


def apply_changes(genre: str, design: dict, changes: dict[str, Any]):
    """Return a validated design with the catalog changes applied, or raise DnaError."""
    specs = {c.id: (c, put) for c, _, put in catalog(genre, design)}
    if not specs:
        raise DnaError("Remixing is available for platformers and runners. Top-down adventures are coming next.")
    data = deepcopy(design)
    for key, value in changes.items():
        if key not in specs:
            raise DnaError(f"'{key}' is not an editable part of this game")
        control, put = specs[key]
        allowed = [o.value for o in control.options]
        if control.type == "toggle":
            value = bool(value)
        elif control.type == "multi":
            if not isinstance(value, list) or any(v not in allowed for v in value):
                raise DnaError(f"{control.label}: choose from {', '.join(map(str, allowed))}")
        elif value not in allowed:
            raise DnaError(f"{control.label}: choose from {', '.join(map(str, allowed))}")
        put(data, value)
    contract = GameDesign if genre == "platformer" else RunnerDesign
    try:
        return contract.model_validate(data)
    except ValidationError as exc:
        first = exc.errors(include_url=False)[0]
        raise DnaError(f"That combination is not supported yet: {first['msg']}") from exc


# ---------------------------------------------------------------------------
# World Recipe cards
# ---------------------------------------------------------------------------
def _label(control: Control) -> str:
    v = control.value
    if control.type == "toggle":
        return "on" if v else "off"
    if control.type == "multi":
        names = {o.value: o.label for o in control.options}
        return ", ".join(names.get(x, str(x)) for x in v) or "none"
    return next((o.label for o in control.options if o.value == v), str(v))


def rule_cards(genre: str, design: dict, ctrls: list[Control]) -> list[Card]:
    by = {c.id: c for c in ctrls}
    on = lambda key: by.get(key) and by[key].value  # noqa: E731
    lab = lambda key: _label(by[key]) if key in by else ""  # noqa: E731
    if genre == "runner":
        return [
            Card(id="setting", title="Setting", icon="setting", summary=f"A {lab('theme').lower()} course with a {lab('player').lower()} hero.",
                 tags=[lab("theme"), lab("player")], controls=["theme", "player"]),
            Card(id="traversal", title="Movement", icon="traversal", summary=f"{lab('mode')} through an {'endless' if on('endless') else 'finite'} stream.",
                 tags=[lab("mode"), "Endless" if on("endless") else "Finish line"], controls=["mode", "endless"]),
            Card(id="hazards", title="Obstacles", icon="hazards", summary=f"Dodge {lab('obstacles').lower()}.",
                 tags=[o.capitalize() for o in by["obstacles"].value][:4], controls=["obstacles"]),
            Card(id="mood", title="Pace", icon="mood", summary=f"{lab('difficulty')} difficulty with {lab('progression').lower()} speed-ups.",
                 tags=[lab("difficulty"), lab("progression")], controls=["difficulty", "progression"]),
        ]
    if design.get("boss"):
        boss = design["boss"]
        return [
            Card(id="setting", title="Arena", icon="setting", summary=f"A {lab('theme').lower()} arena for a one-on-one duel.", tags=[lab("theme")], controls=["theme"]),
            Card(id="enemies", title="Boss", icon="enemies", summary=f"{boss.get('name', 'The boss')} attacks with {', '.join(boss.get('patterns', []))}.",
                 tags=[p.capitalize() for p in boss.get("patterns", [])], controls=["boss_health", "boss_slam"]),
            Card(id="mood", title="Mood", icon="mood", summary=str(design.get("premise", ""))[:200], tags=[lab("difficulty")], controls=["difficulty"]),
        ]
    stages = design.get("level_count", 1)
    hazards = [c.label for c in ctrls if c.id in ("spikes", "falling_icicles", "timed_hazards") and c.value]
    moves = ["Run", "Jump"] + [c.label for c in ctrls if c.id in ("double_jump", "dash", "moving_platforms", "slippery") and c.value]
    return [
        Card(id="setting", title="Setting", icon="setting",
             summary=f"A {lab('theme').lower()} {lab('topology').lower()} across {stages} stage{'s' if stages > 1 else ''}.",
             tags=[lab("theme"), lab("topology")], controls=["theme", "topology", "level_count"]),
        Card(id="traversal", title="Traversal", icon="traversal", summary=", ".join(moves) + f", over {lab('gap_size').lower()} gaps.",
             tags=moves[2:5] or ["Run & jump"], controls=["double_jump", "dash", "gap_size", "moving_platforms", "slippery"]),
        Card(id="hazards", title="Hazards", icon="hazards",
             summary=(f"{lab('enemy_density')} enemies" + (f" ({lab('enemy_types').lower()})" if on("enemy_density") else "") +
                      (f", plus {', '.join(h.lower() for h in hazards)}." if hazards else ".")),
             tags=(hazards + ([lab("enemy_density") + " enemies"] if on("enemy_density") else []))[:4] or ["Peaceful"],
             controls=["enemy_density", "enemy_types", "player_attack", "spikes", "falling_icicles", "timed_hazards"]),
        Card(id="rewards", title="Rewards", icon="rewards",
             summary=(f"Collect {lab('collectible').lower()}, then reach the {lab('exit_style').lower()}." if design.get("objective") == "collect_and_exit"
                      else f"Reach the {lab('exit_style').lower()}" + (f" and find {lab('collectible').lower()} on the way." if on("collectibles_enabled") else ".")),
             tags=[t for t in (lab("collectible") if on("collectibles_enabled") else "", "Checkpoints" if on("checkpoints") else "", lab("exit_style")) if t],
             controls=["collectibles_enabled", "collectible", "objective", "checkpoints", "exit_style", "exit_indicator"]),
        Card(id="mood", title="Mood", icon="mood", summary=str(design.get("premise", ""))[:200], tags=[lab("difficulty")], controls=["difficulty"]),
    ]


def _sanitize(cards: list[Card], ctrls: list[Control]) -> list[Card]:
    known = [c.id for c in ctrls]
    used: set[str] = set()
    clean: list[Card] = []
    for card in cards:
        ids = []
        for cid in card.controls:
            if cid in known and cid not in used:
                ids.append(cid)
                used.add(cid)
        card = card.model_copy(update={"controls": ids, "tags": [t[:24] for t in card.tags][:4]})
        if ids or card.summary:
            clean.append(card)
    rest = [cid for cid in known if cid not in used]
    if rest:
        clean.append(Card(id="more", title="More tuning", icon="style", summary="Everything else you can change.", controls=rest))
    return clean


def model_cards(genre: str, design: dict, ctrls: list[Control], provider) -> list[Card]:
    """Ask the model to group the catalog for this game. Validated; never adds controls."""
    from services.design_validation import decode
    catalog_text = json.dumps([{"id": c.id, "label": c.label, "current": _label(c)} for c in ctrls])
    system = (
        "You organise the editable settings of a generated 2D game into 3-6 'World Recipe' cards for a "
        "beginner-friendly editor. Use ONLY the control ids provided, each at most once; put every control "
        "in some card. Name cards to suit THIS game (e.g. Setting, Traversal, Hazards, Rewards, Mood, Boss). "
        "Write a vivid one-sentence summary (max 150 chars) describing the current game, and 2-4 short tags. "
        f"icon must be one of {', '.join(CARD_ICONS)}. Return ONLY JSON: "
        '{"cards":[{"id":"snake_case","title":"...","icon":"...","summary":"...","tags":["..."],"controls":["id"]}]}'
    )
    summary = {k: design.get(k) for k in ("title", "premise", "theme", "topology", "mode", "difficulty", "level_count", "boss") if k in design}
    user = f"Genre: {genre}\nGame: {json.dumps(summary)}\nControls: {catalog_text}"
    result = provider.complete(system, user)
    parsed = CardSet.model_validate(decode(result.text))
    return _sanitize(parsed.cards, ctrls)


def live_provider():
    """The configured model provider, or None when only the offline mock is available."""
    try:
        from providers.factory import get_provider
        from providers.mock import MockModelProvider
        provider = get_provider()
        return None if isinstance(provider, MockModelProvider) else provider
    except Exception:
        return None


def design_hash(design: dict) -> str:
    return hashlib.sha256(json.dumps(design, sort_keys=True).encode()).hexdigest()[:16]


def build_recipe(genre: str, design: dict, use_model: bool) -> dict:
    ctrls = controls(genre, design)
    source = "rules"
    cards = rule_cards(genre, design, ctrls) if ctrls else []
    if ctrls and use_model:
        provider = live_provider()
        if provider is not None:
            try:
                cards = model_cards(genre, design, ctrls, provider)
                source = "model"
            except Exception:
                source = "rules"
    return {"design_hash": design_hash(design), "source": source, "cards": [c.model_dump() for c in _sanitize(cards, ctrls)] if ctrls else []}


# ---------------------------------------------------------------------------
# One-click refinements and free-text refinement
# ---------------------------------------------------------------------------
def _step(ctrl: Control | None, delta: int):
    if not ctrl or not ctrl.options:
        return None
    values = [o.value for o in ctrl.options]
    if ctrl.value not in values:
        return None
    i = values.index(ctrl.value) + delta
    return values[i] if 0 <= i < len(values) else None


def refinements(genre: str, ctrls: list[Control]) -> list[dict]:
    by = {c.id: c for c in ctrls}
    out: list[dict] = []

    def add(rid: str, label: str, icon: str, changes: dict):
        changes = {k: v for k, v in changes.items() if v is not None and k in by and by[k].value != v}
        if changes:
            out.append({"id": rid, "label": label, "icon": icon, "changes": changes})

    add("harder", "Make it harder", "harder", {"difficulty": _step(by.get("difficulty"), 1), "gap_size": _step(by.get("gap_size"), 1),
                                                 "enemy_density": _step(by.get("enemy_density"), 1), "boss_health": _step(by.get("boss_health"), 1)})
    add("easier", "Make it easier", "easier", {"difficulty": _step(by.get("difficulty"), -1), "gap_size": _step(by.get("gap_size"), -1),
                                                 "enemy_density": _step(by.get("enemy_density"), -1), "checkpoints": True, "boss_health": _step(by.get("boss_health"), -1)})
    if genre == "platformer":
        add("vertical", "More vertical", "vertical", {"topology": "ascent", "double_jump": True})
        add("enemies", "Add enemies", "enemies", {"enemy_density": _step(by.get("enemy_density"), 1) or None})
        add("collectibles", "More collectibles", "collectibles", {"collectibles_enabled": True, "objective": "collect_and_exit"})
        add("night", "Set at night", "night", {"theme": "twilight"})
        add("ice", "Make it icy", "ice", {"theme": "ice", "slippery": True, "falling_icicles": True})
        add("moving", "Moving platforms", "moving", {"moving_platforms": True})
        add("cozy", "Make it cozy", "cozy", {"enemy_density": 0, "spikes": False, "falling_icicles": False, "timed_hazards": False, "difficulty": "relaxed"})
    if genre == "runner":
        add("fly", "Switch to flying", "vertical", {"mode": "flap"})
        add("run", "Switch to running", "vertical", {"mode": "ground"})
        add("lasers", "Add lasers", "hazards", {"obstacles": sorted(set((by["obstacles"].value if "obstacles" in by else []) + ["laser"]))})
        add("finish", "Add a finish line", "collectibles", {"endless": False})
        add("night", "Neon night", "night", {"theme": "neon"})
    return out[:8]


KEYWORDS: list[tuple[str, dict]] = [
    (r"\bharder|more difficult|challenging", {"difficulty": "+1", "gap_size": "+1"}),
    (r"\beasier|less difficult|relax", {"difficulty": "-1", "gap_size": "-1"}),
    (r"\bnight|twilight|dusk|stars", {"theme": "twilight"}),
    (r"\bice|icy|frozen|snow", {"theme": "ice"}),
    (r"\bforest|woods|jungle", {"theme": "forest"}),
    (r"\bfactory|industrial|robot", {"theme": "industrial"}),
    (r"\bneon|cyber", {"theme": "neon"}),
    (r"\bsky\b|clouds", {"theme": "sky"}),
    (r"\bdouble jump", {"double_jump": True}),
    (r"\bdash", {"dash": True}),
    (r"\bmoving platform", {"moving_platforms": True}),
    (r"\bslippery", {"slippery": True}),
    (r"\bicicle", {"falling_icicles": True}),
    (r"\bspike", {"spikes": True}),
    (r"\bmore enem|add enem", {"enemy_density": "+1"}),
    (r"\bno enem|fewer enem|remove enem", {"enemy_density": 0}),
    (r"\bcheckpoint", {"checkpoints": True}),
    (r"\bcollect|crystal|gem", {"collectibles_enabled": True}),
    (r"\brelic", {"collectible": "relics"}),
    (r"\btower|vertical|climb", {"topology": "ascent"}),
    (r"\bcave|cavern|underground", {"topology": "cavern"}),
    (r"\b(two|2) (stages|levels)", {"level_count": 2}),
    (r"\b(three|3) (stages|levels)", {"level_count": 3}),
    (r"\bfly|flap", {"mode": "flap"}),
    (r"\blaser", {"obstacles": "+laser"}),
]


def _resolve(by: dict[str, Control], key: str, value: Any):
    ctrl = by.get(key)
    if ctrl is None:
        return None
    if value in ("+1", "-1"):
        return _step(ctrl, int(value))
    if isinstance(value, str) and value.startswith("+") and ctrl.type == "multi":
        return sorted(set(ctrl.value) | {value[1:]})
    return value


def rule_refinement(text: str, ctrls: list[Control]) -> dict:
    by = {c.id: c for c in ctrls}
    changes: dict[str, Any] = {}
    for pattern, wanted in KEYWORDS:
        if re.search(pattern, text, re.I):
            for key, value in wanted.items():
                resolved = _resolve(by, key, value)
                if resolved is not None and by[key].value != resolved:
                    changes[key] = resolved
    return changes


def interpret_refinement(genre: str, design: dict, text: str) -> dict:
    """Map a free-text request onto catalog changes. The model may only pick catalog values."""
    ctrls = controls(genre, design)
    by = {c.id: c for c in ctrls}
    provider = live_provider()
    if provider is not None:
        try:
            from services.design_validation import decode
            spec = [{"id": c.id, "label": c.label, "type": c.type, "current": c.value, "allowed": [o.value for o in c.options] or [True, False]} for c in ctrls]
            system = ("Translate a creator's request into changes to a 2D game's settings. Use ONLY these control ids and allowed values; "
                      "for type multi give a list of allowed values. Omit settings that should not change. If part of the request cannot be "
                      "expressed with these controls, say so in 'unsupported'. Return ONLY JSON: "
                      '{"changes":{"id":value},"explanation":"one short sentence","unsupported":["..."]}\nControls: ' + json.dumps(spec))
            raw = decode(provider.complete(system, text[:500]).text)
            changes = {}
            for key, value in (raw.get("changes") or {}).items():
                if key in by:
                    changes[key] = value
            apply_changes(genre, design, changes)  # validates values; raises DnaError when invalid
            return {"changes": changes, "explanation": str(raw.get("explanation", ""))[:200],
                    "unsupported": [str(u)[:120] for u in raw.get("unsupported", [])][:4], "source": "model"}
        except Exception:
            pass
    changes = rule_refinement(text, ctrls)
    unsupported = [m.group(0) for m in re.finditer(r"triple[ -]jump|back ?flip|wall[ -]jump|wall[ -]climb|glid(?:e|ing)|grappl\w*|swim\w*|multiplayer|3d", text, re.I)]
    return {"changes": changes, "source": "rules", "unsupported": unsupported,
            "explanation": "Matched your request to these settings." if changes else
            "I couldn't match that to a setting this game supports yet. Try the cards below."}


# ---------------------------------------------------------------------------
# Playtest insights and tested mechanics (from existing QA evidence)
# ---------------------------------------------------------------------------
MECHANIC_LABELS = {
    "horizontal_movement": "Movement (left/right)", "jump_gravity_landing": "Jump and landing", "double_jump": "Double jump",
    "dash": "Dash", "moving_platform_motion": "Moving platforms", "collectible_overlap": "Collectibles", "win_condition": "Level exit (goal)",
    "checkpoint_respawn": "Checkpoints", "later_checkpoint_respawn": "Later checkpoints", "hazard_damage": "Hazard damage",
    "enemy_behaviors": "Enemy behaviours", "enemy_movement": "Enemy movement", "falling_icicle_cycle": "Falling icicles",
    "timed_hazard_cycle": "Timed machinery", "slippery_momentum": "Slippery ground", "player_attack_damage": "Player attack",
    "level_transitions": "Stage transitions", "restart_reset": "Restart", "whole_game_restart": "Restart", "rapid_restart": "Restart",
    "mandatory_route_edges": "Every jump on the route", "no_runtime_exceptions": "No runtime errors", "canvas_and_assets": "Artwork loads",
    "exit_indicator_animation": "Exit effect", "runner_input": "Jump / flap input", "obstacle_collision": "Obstacle collision",
    "score_once": "Scoring", "repeatable_flap": "Repeatable flap", "boss_charge": "Boss charge attack", "boss_volley": "Boss volley",
    "boss_slam": "Boss slam", "boss_duel": "Boss duel", "top_down_horizontal_movement": "Movement", "top_down_vertical_movement": "Movement",
    "area_transition": "Area transitions", "adventure_completion": "Quest completion", "locked_exit": "Locked exit",
}


def _latest_qa(artifacts: dict) -> dict | None:
    retests = sorted((n for n in artifacts if re.fullmatch(r"qa_retest_\d+\.json", n)), key=lambda n: int(re.findall(r"\d+", n)[0]))
    return artifacts.get(retests[-1] if retests else "qa_report.json")


def playtest(artifacts: dict, spec: dict | None) -> dict:
    qa = _latest_qa(artifacts) or {}
    checks = qa.get("checks", []) or []
    by = {c["id"]: c for c in checks}
    mechanics: list[dict] = []
    seen: set[str] = set()
    for c in checks:
        label = MECHANIC_LABELS.get(c["id"]) or (c["id"].replace("_", " ").capitalize() if c.get("critical", True) else None)
        if label and label not in seen:
            seen.add(label)
            mechanics.append({"id": c["id"], "label": label, "passed": bool(c["passed"])})
    insights: list[dict] = []
    failed = [c for c in checks if not c["passed"] and c.get("critical", True)]
    if failed:
        names = [MECHANIC_LABELS.get(c["id"]) or c["id"].replace("_", " ") for c in failed]
        insights.append({"id": "failed", "label": f"{len(failed)} check{'s' if len(failed) > 1 else ''} failed", "passed": False,
                         "detail": "Failed: " + ", ".join(names[:4]) + "."})
    if checks:
        complete_ids = [i for i in ("win_condition", "adventure_completion", "boss_duel", "composition_contract", "runner_input") if i in by]
        if complete_ids:
            ok = all(by[i]["passed"] for i in complete_ids)
            insights.append({"id": "completable", "label": "Level is completable" if ok else "Completion check failed", "passed": ok,
                             "detail": "The goal triggered in a real browser playtest." if ok else "The goal did not trigger in the playtest."})
        validation = artifacts.get("validation.json") or {}
        route = [c for c in validation.get("checks", []) if str(c.get("id", "")).startswith(("route_", "stage_"))]
        if route:
            ok = all(c.get("passed") for c in route)
            insights.append({"id": "fair", "label": "Every jump is reachable" if ok else "A jump may be out of reach", "passed": ok,
                             "detail": f"{sum(bool(c.get('passed')) for c in route)}/{len(route)} jumps fit within 85% of the player's reach."})
        if spec and spec.get("genre") == "platformer" and "collectible_overlap" in by:
            total = (spec.get("objective") or {}).get("total", 0)
            ok = by["collectible_overlap"]["passed"]
            insights.append({"id": "collectibles", "label": "Collectibles are reachable" if ok else "Collectible pickup failed", "passed": ok,
                             "detail": f"{total} {spec.get('collectible', 'crystals')} placed; pickup verified in browser."})
        if "no_runtime_exceptions" in by or "browser_execution" in by:
            ok = all(by[i]["passed"] for i in ("no_runtime_exceptions", "browser_execution") if i in by)
            insights.append({"id": "stable", "label": "Runs without errors" if ok else "Runtime errors detected", "passed": ok,
                             "detail": "No page errors during the automated session."})
    return {"overall": qa.get("overall"), "insights": insights, "mechanics": mechanics[:14],
            "scope": qa.get("scope", "Automated functional checks; not a measure of fun.")}
