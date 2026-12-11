import ast, json, re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'output/defense'
OUT.mkdir(parents=True,exist_ok=True)
inventory=json.loads((ROOT/'tmp/defense/source_inventory.json').read_text())
index={f['path']:f for f in inventory}

PURPOSE={
'aether-backend/main.py':'Application entry point. Registers seven API routers, local CORS and startup seeding/interrupted-job cleanup.',
'aether-backend/auth.py':'Legacy HTTPBearer dependency and local HS256 JWT verification. Not attached to the active v2 job routes.',
'aether-backend/database.py':'In-memory Motor-like collections/cursors for legacy platform records. Not the SQLite generation store.',
'aether-backend/models.py':'Legacy platform request/response models for games, users, stats and the original generator.',
'aether-backend/seed_data.py':'Populates prototype users/games for legacy gallery demonstrations during startup.',
'aether-backend/providers/base.py':'Provider protocol, completion envelope, typed error codes and process-level request counters.',
'aether-backend/providers/factory.py':'Loads provider configuration, supports injected test provider and selects mock/openai_compat.',
'aether-backend/providers/mock.py':'Explicit deterministic legacy planning/repair responder for offline development and tests.',
'aether-backend/providers/openai_compat.py':'HTTP chat-completions transport, bounded status-specific retries, model fallback and response extraction.',
'aether-backend/routes/platformer.py':'Active v2 lifecycle despite its historical filename. Accepts jobs, dispatches families, persists artifacts, runs QA, performs route repair and re-verification.',
'aether-backend/routes/games_v1.py':'Older arena REST submission/status/spec/QA/events/health and allowlisted artifact download endpoints.',
'aether-backend/routes/generate.py':'Original mock generation endpoint. Returns fixed blueprint after simulated delay; active Studio does not use it.',
'aether-backend/routes/auth.py':'Prototype local registration/login, SHA-256 password hashing and 72-hour JWT issuance.',
'aether-backend/routes/games.py':'Legacy personal library/public feed/save/rename/pin/publish/delete/stat routes using in-memory saved_games.',
'aether-backend/routes/social.py':'Legacy likes, comments, shares and liked-state endpoints with prototype counters.',
'aether-backend/routes/users.py':'Legacy profile and aggregate saved-game stats endpoint.',
'aether-backend/schemas/api.py':'V1 arena HTTP request/status/QA/event/health contracts; not the current v2 Generate model.',
'aether-backend/schemas/game_ir.py':'V1 arena domain types, legal bounds, numeric patch type and clamped patch application.',
'aether-backend/schemas/platformer.py':'Platformer design/section/interaction/goal/boss and concrete IR models with dependency/reference validation.',
'aether-backend/schemas/adventure.py':'Adventure area/biome/actor/dialogue/quest and concrete map models with resource/reference/progression constraints.',
'aether-backend/schemas/runner.py':'Runner/flap design, difficulty defaults, physics constraints and schema 2.2 IR.',
'aether-backend/schemas/assets.py':'Resolved artwork data, dimensions/animation/body metadata and visual-family/license coherence checks.',
'aether-backend/schemas/gameplay.py':'Top-down health, timed attack, enemy archetype, spawning and outcome components with resource-budget validation.',
'aether-backend/services/semantic_intent.py':'Active semantic interpretation, source grounding, capability/control feasibility and requirement-to-IR/runtime fidelity.',
'aether-backend/services/design_validation.py':'JSON decode and one-correction planning boundary, preserving invalid candidates and diagnostic fields.',
'aether-backend/services/design_repair.py':'Local bounded section/gate dependency repair and stable same-area quest prerequisite ordering.',
'aether-backend/services/platformer.py':'Live/fixture platformer design, explicit phrase guards, seeded geometry, campaign expansion and ballistic/static validation.',
'aether-backend/services/adventure.py':'Adventure live/fixture planning, exclusions/return-loop normalization, world construction delegation, flood-fill/resource replay and assets.',
'aether-backend/services/adventure_pipeline.py':'V2 adventure lifecycle: planning, art selection, construction/fidelity/static validation, QA, evidence and final state.',
'aether-backend/services/adventure_world.py':'Seeded 48x32 spatial grammars, protected paths, sealed chambers, prerequisite placement, actors and decoration.',
'aether-backend/services/adventure_assets.py':'Registered coherent art selection, catalog integrity validation and safe resource redistribution allowlist.',
'aether-backend/services/game_factory.py':'Fixture keyword family routing and typed dispatch when parsing a saved concrete IR.',
'aether-backend/services/runner.py':'Runner live/fixture planning, semantic tuning bindings, IR assembly and v2 QA/finalization.',
'aether-backend/services/boss.py':'Specialized dedicated one-boss arena constructor; replaces normal platformer traversal assembly.',
'aether-backend/services/gameplay.py':'Explicit platformer mechanic guards, goal compilation, entity IDs, shared switch/door links and timer/supply validation.',
'aether-backend/services/capabilities.py':'Bounded platformer phrase extraction and construction/runtime witnesses, distinct from semantic Intent.',
'aether-backend/services/platformer_qa.py':'Chromium platformer tests, controlled route launches, mechanic probes and delegation to component QA.',
'aether-backend/services/gameplay_qa.py':'Focused browser checks for platformer goals, interaction links, combat, world effects and campaign transitions.',
'aether-backend/services/adventure_qa.py':'Chromium adventure movement/art/dialogue/quest/door/combat/transition/restart probes with controlled placement.',
'aether-backend/services/boss_qa.py':'Dedicated boss browser probes using disclosed clock/position/final-HP control plus real projectiles and collisions.',
'aether-backend/services/composition_qa.py':'Browser checks for top-down spawn safety, real timed sequences, roles, feedback, damage, score and restart.',
'aether-backend/services/runner_qa.py':'Runner real input/focus checks plus controlled collision/scoring and accelerated bounded-stream probes.',
'aether-backend/services/job_store.py':'SQLite generation row CRUD, serialized metadata, queue queries and interrupted-job startup handling.',
'aether-backend/services/event_store.py':'Append-only-by-service SQLite lifecycle events, optional rationale/diff and retrieval by event ID.',
'aether-backend/services/orchestrator.py':'V1 arena queue/worker state machine, trace/artifact writing, QA subprocess and two-round numeric repair lifecycle. V2 reuses artifact-root resolution.',
'aether-backend/services/planner.py':'V1 arena system prompt derived from schema, local validation, bounded correction and result/provenance structure.',
'aether-backend/services/validator.py':'V1 arena Pydantic validation plus objective supply/attack compatibility and code-like/URL text guards.',
'aether-backend/services/repair.py':'V1 model-proposed allowlisted numeric repair, rejected unknown/no-op/invalid patches and recorded diff.',
'aether-backend/services/qa_runner.py':'V1 arena Playwright check suite and explicitly patchable versus non-patchable failures.',
'aether-backend/services/game_registry.py':'Built-in v1 demo specifications and their resolution. Not a generated cloud game catalog.',
'aether-frontend/src/main.tsx':'Browser entry point. Imports global CSS and mounts App under React StrictMode.',
'aether-frontend/src/App.tsx':'BrowserRouter and lazy dispatch: root/forge/studio use Studio, remaining routes load LegacyApp.',
'aether-frontend/src/LegacyApp.tsx':'Older dark UI layout, sidebar/profile and Auth/Nexus/Vault/PlayGame routes; its Forge route is intercepted by App.',
'aether-frontend/src/pages/Studio.tsx':'Active landing/workspace/play route. Prompt state, live/fixture submission, polling, samples, family canvas selection, design view and Inspector/export.',
'aether-frontend/src/pages/studio.css':'Active Studio/landing layout, theme, responsive behavior, preview expansion and Inspector styling.',
'aether-frontend/src/pages/Forge.tsx':'Legacy v1 generation laboratory, polling/events/QA/trace, saved demos and fallback presentation.',
'aether-frontend/src/pages/PlayGame.tsx':'Legacy arena play route, sample/fallback/spec loading, GameCanvas, HUD and restart UI.',
'aether-frontend/src/pages/Auth.tsx':'Legacy local login/register form that calls lib/api.ts and updates the auth store.',
'aether-frontend/src/pages/Nexus.tsx':'Legacy public saved-game gallery/social presentation; not automatic v2 job publication.',
'aether-frontend/src/pages/Vault.tsx':'Legacy user profile/library/dashboard actions and statistics.',
'aether-frontend/src/components/PlatformerCanvas.tsx':'React lifecycle wrapper for Phaser PlatformerScene, scaling, input focus, touch controls and cleanup.',
'aether-frontend/src/components/AdventureCanvas.tsx':'Phaser AdventureScene wrapper, touch controls, React mobile status via adventure-ui events and cleanup.',
'aether-frontend/src/components/RunnerCanvas.tsx':'Custom Canvas runner mount, animation frame loop, focus/input/restart, session best and window.__runner hook.',
'aether-frontend/src/components/GameCanvas.tsx':'Legacy Phaser ArenaScene mount and game lifecycle wrapper.',
'aether-frontend/src/components/Sidebar.tsx':'Legacy navigation, library/history, context actions and auth/profile entry points.',
'aether-frontend/src/components/ProfileModal.tsx':'Legacy profile/account statistics modal.',
'aether-frontend/src/components/CommentsModal.tsx':'Legacy comments fetch/post/delete interface using platform game IDs.',
'aether-frontend/src/components/ManifestationCard.tsx':'Legacy saved-game card and social/play/publish-style actions.',
'aether-frontend/src/components/SystemTerminal.tsx':'Legacy status/terminal presentation component; not the backend worker.',
'aether-frontend/src/components/GlassPanel.tsx':'Reusable legacy visual container styling.',
'aether-frontend/src/game/platformer/PlatformerScene.ts':'Actual platformer/boss runtime: loading, world/physics, movement, interactions, AI, damage, HUD, transitions, restart and test hooks.',
'aether-frontend/src/game/platformer/behaviors.ts':'Pure level-setting merge, icicle-state, basic enemy, exit-animation and transition decisions.',
'aether-frontend/src/game/platformer/gameplay.ts':'Pure progress/link/objective engine, trigger sensors, bounded platform motion, enemy FSM and boss FSM.',
'aether-frontend/src/game/platformer/types.ts':'Frontend platformer design/runtime/job response interfaces; compile-time shapes, not runtime JSON validation.',
'aether-frontend/src/game/adventure/AdventureScene.ts':'Actual zero-gravity adventure/composed-survival Phaser scene, tile/actor/collision setup, dialogue, input, combat, scheduling and UI feedback.',
'aether-frontend/src/game/adventure/state.ts':'Pure inventory, event sets, sequential quest/delivery/unlock/area state and restart initialization.',
'aether-frontend/src/game/adventure/behaviors.ts':'Seeded bounded BehaviorWorld spawn/attack scheduler and connected body-clearance spawn candidate generation.',
'aether-frontend/src/game/adventure/regions.ts':'Returns the highest-priority containing biome by reverse region order.',
'aether-frontend/src/game/adventure/art.ts':'Art preloading, authored directional animation registration, collision/origin alignment and terrain role-to-frame mapping.',
'aether-frontend/src/game/adventure/types.ts':'Frontend adventure/area/actor/quest/art/UI types and references to composed gameplay types.',
'aether-frontend/src/game/runner/world.ts':'Runner state and 120 Hz simulation, seeded RNG, jump/flap, scoring, collision, cleanup and restart.',
'aether-frontend/src/game/runner/challenges.ts':'Seeded motif stream, ballistic ground bounds, low/high-speed flap beam search and bounded local construction correction.',
'aether-frontend/src/game/runner/presentation.ts':'ArcadePainter themes, atlas/scene roles, parallax, player poses, obstacles and visual feedback.',
'aether-frontend/src/game/ArenaScene.ts':'Older v1 trusted arena runtime: seeded spawn/layout, enemy behaviors, attacks, objective win/loss, HUD and QA controls.',
'aether-frontend/src/game/gameir.ts':'Frontend v1 arena TypeScript types; some string unions are wider than backend enums.',
'aether-frontend/src/game/qaHook.ts':'Legacy QA hook/state TypeScript definitions, including mutable controlled test operations.',
'aether-frontend/src/game/savedDemos.ts':'Bundled saved arena demo specs, QA/events and metadata for explicitly offline replay.',
'aether-frontend/src/game/feedback.ts':'Shared procedural impact/defeat/collect/activate/windup cues and counters.',
'aether-frontend/src/lib/apiClient.ts':'Legacy v1 game create/status/spec/QA/events HTTP client and explicit mock switch. Active Studio has its own request helper.',
'aether-frontend/src/lib/api.ts':'Legacy local auth, public/library/profile/social HTTP helpers and response types.',
'aether-frontend/src/lib/mockApi.ts':'Frontend-only fake v1 lifecycle and sample response contracts for isolated UI development.',
'aether-frontend/src/lib/supabase.ts':'Supabase client configuration scaffold. Current Auth.tsx does not call it for sign-in.',
'aether-frontend/src/lib/utils.ts':'Small CSS class merging utility.',
'aether-frontend/src/store/store.ts':'Legacy Zustand in-memory user/token store and logout.',
'aether-frontend/src/store/sidebarStore.ts':'Legacy sidebar open/history/profile UI state.',
'aether-frontend/src/data/mockGames.ts':'Static demonstration gallery metadata; displayed genre labels are not engine support promises.',
'aether-frontend/src/index.css':'Global base/legacy typography and theme styles imported at browser startup.',
'aether-frontend/src/App.css':'Existing application stylesheet; follow imports to determine active use rather than assuming all rules drive Studio.',
'aether-frontend/vite.config.ts':'React Vite plugin, loopback dev host and /api proxy to the configured backend.',
'aether-frontend/eslint.config.js':'Frontend source lint configuration and dist exclusion.',
'aether-frontend/postcss.config.js':'PostCSS processing configuration for existing CSS stack.',
'aether-frontend/tailwind.config.js':'Legacy Tailwind content/theme utilities configuration.',
'aether-web/src/app/page.tsx':'Unused Next.js starter home page, separate from the active Vite product.',
'aether-web/src/app/layout.tsx':'Unused Next.js starter root layout and metadata.',
'aether-web/src/app/globals.css':'Unused starter global styling.',
'aether-web/next.config.ts':'Unused starter Next configuration.',
'aether-web/eslint.config.mjs':'Unused starter lint configuration.',
'aether-web/postcss.config.mjs':'Unused starter CSS pipeline configuration.',
}

REFS={
'S01':[('aether-backend/routes/platformer.py',['Generate','run','generate','inspect','spec','reverify_job','reverify'])],
'S02':[('aether-backend/services/semantic_intent.py',['Requirement','Intent','normalize_intent','interpret','planner_catalog','feasibility','fidelity'])],
'S03':[('aether-backend/services/design_validation.py',['DesignFailure','decode','validated_response'])],
'S04':[('aether-backend/schemas/platformer.py',['BossEncounter','GameDesign','LevelIR','PlatformerIR'])],
'S05':[('aether-backend/schemas/adventure.py',['AdventureDesign','AdventureIR','BiomeRegion'])],
'S06':[('aether-backend/schemas/runner.py',['RunnerDesign','RunnerIR'])],
'S07':[('aether-backend/services/platformer.py',['plan','construct','validate_route','enforce_explicit_requirements','progression_specs'])],
'S08':[('aether-backend/services/adventure.py',['plan','construct','validate_world','enforce_requirements','normalize_outdoor_return']),('aether-backend/services/adventure_pipeline.py',['run_adventure'])],
'S09':[('aether-backend/services/runner.py',['plan','construct','run_runner'])],
'S10':[('aether-backend/services/gameplay.py',['compose_intent','compile_goals','compile_interactions','validate_gameplay']),('aether-backend/services/design_repair.py',['repair_dependencies','repair_quest_order'])],
'S11':[('aether-backend/services/adventure_world.py',['build_area'])],
'S12':[(f'aether-backend/services/{x}.py',['run_qa'] if x=='qa_runner' else ['run_browser_qa'] if x!='gameplay_qa' else ['uses_components','verify_gameplay']) for x in ['platformer_qa','adventure_qa','runner_qa','boss_qa','composition_qa','gameplay_qa','qa_runner']],
'S13':[('aether-backend/providers/base.py',['CompletionResult','ModelProvider']),('aether-backend/providers/factory.py',['get_provider'])],
'S14':[('aether-frontend/src/pages/Studio.tsx',['Workspace','generate','request','example','reverify'])],
'S15':[('aether-backend/main.py',['lifespan']),('aether-frontend/src/App.tsx',['Content'])],
'S16':[('aether-frontend/src/components/PlatformerCanvas.tsx',['PlatformerCanvas']),('aether-frontend/src/game/platformer/PlatformerScene.ts',['PlatformerScene.init','PlatformerScene.preload','PlatformerScene.create','PlatformerScene.damage','PlatformerScene.update','PlatformerScene.snapshot'])],
'S17':[('aether-frontend/src/components/RunnerCanvas.tsx',['RunnerCanvas']),('aether-frontend/src/game/runner/world.ts',['RunnerWorld','RunnerWorld.tick','RunnerWorld.step'])],
'S18':[('aether-frontend/src/components/AdventureCanvas.tsx',['AdventureCanvas']),('aether-frontend/src/game/adventure/AdventureScene.ts',['AdventureScene.create','AdventureScene.update','AdventureScene.takeDamage'])],
'S19':[('aether-frontend/vite.config.ts',[])],
'S20':[('aether-backend/services/job_store.py',['init_job_store','create_job','update_job','mark_interrupted_jobs_on_startup'])],
'S21':[('aether-backend/services/capabilities.py',['extract_requirements','requirement_evidence'])],
'S22':[('aether-backend/services/adventure_assets.py',['choose_art','validate_catalog','redistribution_manifest']),('aether-frontend/public/assets/registry.json',[])],
'S23':[('aether-frontend/src/game/adventure/art.ts',['registerAnimations','applyAsset','terrainFrames']),('aether-backend/schemas/assets.py',['AdventureArt'])],
'S24':[('aether-backend/services/event_store.py',['init_event_store','add_event','get_events'])],
'S25':[('aether-backend/database.py',['InMemoryDatabase','get_db'])],
'S26':[('aether-frontend/src/game/adventure/behaviors.ts',['BehaviorWorld','BehaviorWorld.advance','spawnPositions'])],
'S27':[('aether-frontend/src/game/platformer/gameplay.ts',['Gameplay','triggerReady','platformPosition','enemyStep','bossStep']),('aether-frontend/src/game/platformer/behaviors.ts',['iciclePhase','resolveLevel'])],
'S28':[('aether-backend/services/boss.py',['construct_arena'])],
'S29':[('aether-frontend/src/game/adventure/state.ts',['AdventureState','AdventureState.settle','AdventureState.interact','AdventureState.leave'])],
'S30':[('aether-frontend/src/game/adventure/regions.ts',['biomeAt'])],
'S31':[('aether-backend/schemas/gameplay.py',['AttackSequence','EnemyArchetype','SpawnRule','Gameplay'])],
'S32':[('aether-frontend/src/game/runner/challenges.ts',['jumpEnvelope','reachableGate','ChallengeStream'])],
'S33':[('aether-frontend/src/game/runner/presentation.ts',['ArcadePainter'])],
'S34':[('aether-backend/services/orchestrator.py',['run_single_job','trigger_queue_processing']),('aether-backend/services/planner.py',['plan_game'])],
'S35':[('aether-backend/services/repair.py',['propose_repair']),('aether-backend/schemas/game_ir.py',['GameIRPatch','apply_patch'])],
'S36':[('aether-backend/providers/openai_compat.py',['_inspect_429','OpenAICompatProvider.complete','OpenAICompatProvider._trigger_fallback'])],
'S37':[('aether-backend/routes/auth.py',['hash_password','create_token','register','login']),('aether-backend/auth.py',['get_current_user']),('aether-frontend/src/pages/Auth.tsx',['Auth'])],
'S38':[('docs/eval/eval_openai_compat_gemini-3.5-flash-lite_20261016_091754.json',[]),('docs/ITERATION10_RESULTS.md',[])],
'S39':[('aether-frontend/src/game/ArenaScene.ts',['ArenaScene.create','ArenaScene.handleAttack','ArenaScene.update','ArenaScene.restartGame']),('aether-frontend/src/components/GameCanvas.tsx',[])],
}

def symbols_for(path,names):
    f=index.get(path); by={s['name']:s for s in f['symbols']} if f else {}
    result=[]
    for name in names:
        if name not in by: raise ValueError(f'Missing reference {path} {name}')
        result.append(f"{name} line {by[name]['line']}")
    return ', '.join(result)

refs=[]
for ref, entries in REFS.items():
    refs.append(f'**{ref}**')
    for path,names in entries:
        if not (ROOT/path).is_file(): raise ValueError(path)
        funcs=symbols_for(path,names)
        refs.append(f'- {path}'+(f' - {funcs}' if funcs else ' - whole file'))
    refs.append('')

def purpose(f):
    p=f['path']
    if p in PURPOSE:return PURPOSE[p]
    if p.endswith('/__init__.py'):return 'Python package marker; exposes package structure rather than implementing a game mechanic.'
    if '/tests/' in p:
        if f['doc']:return re.sub(r'\s+',' ',f['doc']).strip()
        return 'Regression tests for '+Path(p).stem.replace('test_','').replace('_',' ')+'. Named test definitions in the companion atlas identify the cases.'
    if p.startswith('scripts/') or '/scripts/' in p:
        base=Path(p).name
        script_purposes={
        'start_all.ps1':'Local launcher for backend/frontend, provider health check and Studio browser. -Mock opens explicit fixture mode.',
        'stop_all.ps1':'Local server teardown utility. Review selected ports/processes before use on a shared machine.',
        'run_eval.py':'Older arena full-pipeline benchmark runner, budget accounting, QA/evaluation records and result export.',
        'run_real_eval.ps1':'PowerShell entry point for configured real-model arena evaluation; this can consume provider requests.',
        'aggregate_eval_results.py':'Aggregates saved legacy evaluation JSON into a chronological report. Does not establish current multi-genre success.',
        'run_planner_bench.py':'Planner benchmark entry point; root version delegates to the backend implementation. Real-provider mode can consume requests.',
        'try_planner.py':'Planner command-line probe; root version delegates to backend implementation. Inspect provider before running.',
        'api_walk.py':'Legacy v1 API acceptance walkthrough with deliberately fake QA/provider support for lifecycle testing, not real-play evidence.',
        'run_qa_all.py':'Browser QA across built-in legacy arena demo routes.',
        'run_qa_fixtures.py':'Intentionally broken legacy runtime fixtures that should fail selected QA checks.',
        'check_movement.py':'Movement and wall-sliding consistency probe/wrapper for the older arena runtime.',
        'ui_smoke.py':'Older UI smoke-test entry point; root version delegates to backend driver. Selectors may reflect its original UI generation.',
        'e2e_smoke.py':'Legacy v1 server/submission/poll/spec/browser integration driver. Inspect provider mode and port ownership before execution.',
        'repair_demo.py':'Legacy numeric-repair demonstration with selectable offline/real-provider behavior and recorded diffs.',
        'demo_check.py':'Checks provider configuration, backend/frontend and saved fallbacks. Optional ping can issue a real provider request.',
        'make_fallback.py':'Packages selected saved arena evaluation specs/reports/events into public offline demo resources.',
        'run_variety_qa.py':'Runs browser probes over older arena enemy/layout variety demos and can produce a contact sheet.',
        'capture_theme_screenshots.py':'Captures older arena theme demo screenshots and a visual contact sheet.',
        'platformer_fixtures.py':'Rebuilds explicit deterministic platformer fixture JSON. This changes sample files rather than calling a model.',
        'build_adventure_catalog.py':'Curates registered source artwork into terrain/animation/role metadata and validates resources; downloaded demo code is not the runtime.',
        'upgrade_adventure_art.py':'Developer-applied art upgrade for saved adventure jobs while preserving original design/geometry evidence; requires runtime re-verification.',
        'evaluate_platformers.py':'Submits persisted platformer evaluations, keeping fixture/live modes and verification distinct. Live mode consumes provider requests.',
        'evaluate_iteration2.py':'Historical persisted-API acceptance evaluation for selected prompts. Inspect mode and current interpretation/designer call count.',
        'trace_iteration2.py':'Records actual parser/planner/construction contracts for diagnosis, with explicit provider provenance.',
        'check_studio_ui.py':'Active creator UI checks; can inspect a saved job, restart and JSON artifact export.',
        'check_iteration2_generation_flow.py':'Creator submission and configured timer regression driver. Does not substitute client-side progress for backend events.',
        'check_iteration5_ui.py':'Creator integration probe using an explicit offline submission.',
        'check_iteration7.py':'Focused multi-family browser acceptance using saved/fixture inputs rather than new model inference.',
        'check_iteration7_api.py':'Persisted API integration driver with fixture/live options. Live work includes current semantic and design boundaries.',
        'check_iteration7_creator.py':'Creator submission, Inspector, controls and mobile tap probes in explicit offline mode.',
        'check_iteration8.py':'Fixture-backed runner Chromium and real-key control checks, separate from controlled-state functional probes.',
        'check_iteration9.py':'Focused typed gameplay composition acceptance driver and runtime evidence collection.',
        'check_iteration10.py':'Replays captured production decisions through real family browser adapters without new provider inference.',
        'live_iteration9.py':'Explicit live semantic/designer verification of selected cases with bounded corrections. Consumes provider requests.',
        'live_iteration10.py':'Runs current live cases under a shared budget or replays captured decisions with --replay; provenance categories must stay distinct.',
        'resume_iteration10.py':'Recovers saved interpretation/design decisions after a developer fix and may use a fresh design completion.',
        'replay_iteration9_api.py':'Injects captured model decisions into the actual persisted API/browser lifecycle, with no fresh provider inference.',
        'play_iteration10.py':'Real-time survival and runner trajectory checks. Adventure evasion uses disclosed teleports; runner trajectories use real keyboard controls.',
        'prepare_iteration8.py':'Creates deterministic runner acceptance configurations for local verification.',
        'retest_iteration7_live.py':'Re-verifies a previously saved live design after explicit developer normalization; not a clean fresh generation.',
        'rebuild_adventure_job.py':'Reconstructs a saved adventure design with current builder code, preserving provenance rather than asking the model again.',
        'rebuild_iteration2.py':'Developer rebuild of saved platformer designs and evidence; not an automatic repair agent result.',
        'rebuild_iteration5.py':'Developer rebuild of saved adventure designs using the configured local database/artifact root.',
        'rebuild_iteration6.py':'Developer rebuild of saved adventure designs followed by explicit browser retests.',
        'verify_iteration3.py':'Platformer/campaign runtime acceptance driver; optional live mode consumes provider work, fixture probes use controlled positions.',
        'verify_iteration4.py':'Focused mechanic/campaign acceptance with deterministic and optional live cases.',
        'verify_iteration5.py':'Adventure acceptance submissions through the API with fixture/live selection. Older call-count comments can predate semantic interpretation.',
        'verify_iteration6.py':'Adventure world/runtime acceptance, with explicit deterministic and optional live paths.',
        'verify_iteration9_examples.py':'Runs representative offline examples through the existing genre-specific browser QA adapters.',
        'verify_pipeline_e2e.py':'Historical Forge UI end-to-end repair driver. Its selectors and /forge assumptions need checking against the active Studio interception.',
        'verify_slow_player_qa.py':'Legacy arena regression for minimum-speed wall reach and whether failure classification permits numeric repair.',
        }
        return script_purposes.get(base,'Verification/development utility for '+Path(p).stem.replace('_',' ')+'. Inspect its arguments and provider mode before running.')
    return 'Supporting configuration or source file; inspect the indexed symbols and imports to locate its exact entry points.'

def group(f):
    p=f['path']
    if '/tests/' in p:return 'Tests'
    if p.startswith('scripts/') or '/scripts/' in p:return 'Development and verification scripts'
    if p.startswith('aether-web/'):return 'Unused Next starter'
    if p.startswith('aether-backend/'):return 'Backend application'
    return 'Frontend application and configuration'

guide=(ROOT/'tmp/defense/guide.md').read_text(encoding='utf-8').replace('{{SOURCE_REFERENCES}}','\n'.join(refs))
guide+='''

## 30 Concrete examples from the saved specifications

### Forest coordinates and runtime assembly

The saved forest sample is The Verdant Passage, schema 2.0, seed 726278652, width 2556 and height 684. Its visible viewport is still 960x540. The first platform has x=0, y=14 and width=8 in tiles: its top is y=504 px and its horizontal range is 0..288 px. The next platform starts at tile x=10 and y=15, so it begins at 360 px and sits 36 px lower, with a 72 px terrain gap between them. Spawn x=90, y=476 is a player reference position near the first platform; the body offsets and gravity settle its actual standing pose.

The sample has speed 250, jump 490, gravity 1100, three health and no extra abilities. Its saved objective requires 12 of 19 crystals and then the exit. This is an existing saved fixture, not evidence that a fresh model just produced those exact numbers, and older fixtures can retain geometry/settings from earlier builder revisions. Today's constructors should be explained from their code; saved specs are concrete runtime inputs, not an immutable builder output formula.

### Village inventory events

The village fixture uses schema 2.1, seed 42 and one 48x32 area. Tile spawn (12,17) maps to pixel center (400,560): 12*32+16 and 17*32+16. combat=false. Its goals are talk to guide, collect three pickups from actor herbs, then deliver three inventory units of item herb to guide.

After one pickup, inventory.herb=1 and collected.herbs=1; its unique pickup instance enters removed. After three, both counts reach three. Talking to the guide at the active delivery verifies inventory.herb>=3, subtracts three, marks that goal complete and returns completed dialogue. The collected historical count remains separate from current inventory. That distinction allows early exploration and prevents repeated delivery credit. The final exit still requires completion.

### Shared factory gate

The captured factory evidence in docs/evidence/iteration10/factory/spec.json contains one all-sources link: sources=[L1_trigger_0,L1_trigger_1], target=L1_door_0, action=open_door. After the first activation, progress.activate contains only that trigger and the door stays solid. After the second, emit() records the door in progress.unlock and the scene disables its body. The first switch can separately enable existing optional moving platforms and another switch disable timed machinery. Those world effects do not turn the optional platform into an exclusive route or the machinery into a literal laser wall; the approximation remains disclosed.

## 31 File atlas and where to find the code

The companion AETHER_Code_Atlas.md lists every maintained code/style file found in the tracked application and script directories, all named Python function/class definitions and TypeScript/JavaScript declarations/methods discovered by parsers, and backend schema field declarations. It also inventories configuration, fixtures, documents and asset groups. Third-party libraries, virtual environments, compiled bundles, caches and historical artifact files are categorized rather than misrepresented as team-authored application code.

The compact catalog below provides a purpose for each maintained file. Use the companion atlas for exact symbol locations and the guide's numbered sections for behavioral explanations. This is a source navigation and preparation reference, not a claim that every possible execution path has been formally verified.
'''
for g in ['Backend application','Frontend application and configuration','Tests','Development and verification scripts','Unused Next starter']:
    guide+=f'\n### {g}\n\n'
    for f in inventory:
        if group(f)!=g:continue
        text=purpose(f)
        if len(text)>430:text=text[:427]+'...'
        guide+=f"**{f['path']}**\n\n{text}\n\n"

(OUT/'AETHER_Defense_Guide.md').write_text(guide,encoding='utf-8')

atlas=['# AETHER Code Atlas','', 'Source snapshot audited 22 October 2026','',
'Use this reference alongside AETHER_Defense_Guide.pdf. Paths are relative to the repository root C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main. Clickable absolute links below open the local source at the indexed line. Line locations can change after edits. No credential values are included.','',
'The atlas inventories maintained application and utility code. Third-party dependency sources, generated bundles, bytecode, environment internals and historical copies are not personal implementation effort. A named definition index is not a line-by-line semantic proof; use the main guide to understand the algorithms and the indexed source to inspect every statement.','']
for g in ['Backend application','Frontend application and configuration','Tests','Development and verification scripts','Unused Next starter']:
    atlas += [f'## {g}','']
    for f in inventory:
        if group(f)!=g:continue
        p=f['path']; absolute=(ROOT/p).as_posix()
        atlas += [f'### {p}','',purpose(f),'',f"Source size: {f['lines']} lines including whitespace/comments. This is not an authorship or effort metric.",'']
        if f['routes']:
            atlas += ['HTTP routes declared here; full prefixes are registered in main.py:','']
            for r in f['routes']:atlas += [f"- {r['method']} {r['path']} at line {r['line']}"]
            atlas += ['']
        if f['symbols']:
            atlas += ['Named definitions and locations:','']
            for s in f['symbols']:
                desc=re.sub(r'\s+',' ',s.get('doc','')).strip()
                if len(desc)>600:desc=desc[:597]+'...'
                if not desc and s['name'].split('.')[-1].startswith('test_'):desc=s['name'].split('.')[-1][5:].replace('_',' ')
                atlas += [f"- [{s['name']}]({absolute}:{s['line']}) - {s['kind']}; lines {s['line']} to {s.get('end',s['line'])}"+(f'. {desc}' if desc else '.')]
            atlas+=['']
        if '/schemas/' in p and p.endswith('.py'):
            tree=ast.parse((ROOT/p).read_text(encoding='utf-8-sig'))
            for cls in [x for x in tree.body if isinstance(x,ast.ClassDef)]:
                fields=[]
                for n in cls.body:
                    if isinstance(n,ast.AnnAssign):fields.append(f'{ast.unparse(n.target)}: {ast.unparse(n.annotation)}'+(f' = {ast.unparse(n.value)}' if n.value else ''))
                if fields:
                    atlas += [f'{cls.name} fields and declared defaults','', '```python',*fields,'```','']
        if f['tests'] and not p.endswith('.py'):atlas+=['Test cases:', '',*[f'- {t}' for t in f['tests']],'']

atlas+=['## Configuration and noncode files','',
'- README.md: current orientation and launch commands, with some historical counts; current source/tests take priority.',
'- .gitignore: ignore rules; already tracked files remain tracked. The backend .env is tracked in this snapshot; do not display its contents in the defense.',
'- aether-backend/requirements.txt: backend declared dependencies; compare imports against a clean install before claiming environment reproducibility.',
'- aether-backend/.env.example: provider/frontend/database variable examples, not a guarantee that each named service is active.',
'- aether-backend/.env: local provider and other configuration. Values intentionally excluded.',
'- aether-backend/pytest.ini: pytest import path/test discovery settings.',
'- pyrefly.toml and aether-backend/pyrefly.toml: Python static-analysis configuration.',
'- aether-backend/bench/prompts.json and stress_prompts.json: curated legacy benchmark inputs.',
'- aether-frontend/package.json and package-lock.json: scripts/dependency constraints and resolved lock; not game blueprints.',
'- aether-frontend/index.html: SPA root HTML loaded by Vite.',
'- aether-frontend/tsconfig.json, tsconfig.app.json, tsconfig.node.json: TypeScript project references and browser/build-tool compiler settings.',
'- aether-frontend/.env.example: frontend configuration examples. Current Studio uses relative /api paths and Vite proxy; legacy clients use VITE_API_URL.',
'- aether-frontend/README.md: frontend setup notes; inspect source for the active route behavior.',
'- aether-web/package.json, lockfile, tsconfig.json, README.md, AGENTS.md and CLAUDE.md: separate starter project setup/instructions, not the active product engine.',
'- aether-frontend/src/assets and aether-web/public: starter/landing/static images; identify actual imports before describing a displayed asset.',
'- Mock Games/*.html: standalone historical mock games. They are not the current v2 generation backend or assembled GameIR runtime.','']

atlas+=['## Fixtures assets and generated data','',
'public/fixtures/*.json are saved concrete v2 specs loaded by Studio sample buttons. Each has an explicit family/schema and selected art; they are not fresh model responses.','']
for p in sorted((ROOT/'aether-frontend/public/fixtures').glob('*.json')):
    d=json.loads(p.read_text(encoding='utf-8'))
    atlas += [f"- {p.relative_to(ROOT).as_posix()}: {d.get('title')} - {d.get('genre')}, schema {d.get('schema_version')}, seed {d.get('seed')}."]
atlas += ['',
'- src/game/sample-*.json: v1 arena sample/negative fixture inputs for different attacks, layouts, enemies and objectives.',
'- public/fallback/manifest.json and subfolders: packaged saved arena result/spec/QA/events metadata for offline demonstration.',
'- public/assets/registry.json: platformer texture/background roles, animation frames and expected file hashes.',
'- public/assets/platformer/*.png and LICENSE files: bundled platformer art and source terms.',
'- public/assets/adventure/registry.json: older Kenney adventure texture metadata.',
'- public/assets/adventure/catalog.json: coherent semantic pack/asset/terrain/animation/license catalog.',
'- public/assets/adventure/library/*: selected source/derived CC0 art and retained license/source records.',
'- public/assets/README.md and adventure/README.md: asset provenance and usage notes.',
'- aether-backend/data/app.db: local SQLite jobs/events. app.db-wal and app.db-shm are SQLite journal/shared-memory companions when present.',
'- aether-backend/artifacts/{UUID}/*: persisted job decisions/specs/validation/QA/screenshots, not code automatically invented by the model.',
'- aether-backend/artifacts/asset-imports/*: downloaded/extracted vendor resources and demo source; exclude these from team-authored coding-effort claims.',
'- docs/evidence/* and docs/eval/*: dated experiment outputs and captured decisions; keep fixture, fresh live, recovered live and replay categories distinct.',
'- backend runs/*.log and iteration server logs: operational diagnostic output.',
'- venv, node_modules, dist, __pycache__, .pytest_cache, .tmp: dependencies or generated files. Many are tracked in this repository, but they are not the maintained source architecture.','']

atlas += ['## Repository documentation inventory','', 'These documents vary in age. Titles are descriptions, not current implementation guarantees.','']
for p in sorted((ROOT/'docs').glob('*.md')):
    lines=p.read_text(encoding='utf-8-sig',errors='replace').splitlines()
    title=next((x.lstrip('# ').strip() for x in lines if x.startswith('#')),'Project notes')
    warning=' Historical baseline; superseded by current source.' if p.name in ('CODEBASE_MAP.md','LIMITATIONS.md','MODULE_OWNERSHIP.md','api-contract.md') else ''
    atlas += [f'- {p.relative_to(ROOT).as_posix()}: {title}.{warning}']

atlas += ['','## Artifact dictionary','',
'Artifact availability is family/stage dependent. A missing file can mean the job failed before that phase or the adapter does not write that artifact.','']
ART={
'semantic_intent.json':'Interpreted control/genre/requirements and interpretation provenance.',
'capability_compatibility.json':'Deterministic supported-control/conflict decision and capability catalog.',
'game_intent.json':'Family summary and requested gameplay; not identical to the semantic Intent contract.',
'model_design.json':'Captured design candidate or serialized typed design depending on adapter; consult validation_attempts for raw candidates.',
'provider.json':'Designer model/provenance/validation information; interpretation provenance also lives in semantic_intent.',
'design_validation.json':'Original/correction candidates and errors, or a failed planning boundary.',
'design_normalization.json':'Inspected local field/dependency transformations.',
'interpretation_guard.json':'Adventure explicit exclusion/resource/text guards.',
'game_design.json':'Typed selected design before final layout correction.',
'final_design.json':'Design after supported local correction/rebuild.',
'game_ir_v2.json':'Concrete current runtime spec; internal schema can be 2.0, 2.1 or 2.2.',
'world_plan.json':'Adventure spatial methods, zones and actor relationships.',
'validation.json':'Static geometry/connectivity/resource/configuration evidence.',
'requirement_report.json':'Family/phrase coverage, construction and selected runtime evidence.',
'semantic_requirement_report.json':'Semantic source requirements bound to actual IR witnesses and named QA.',
'asset_manifest.json':'Registered platformer assets or resolved adventure resources.',
'asset_selection.json':'Adventure resolved coherent family/actor resources.',
'asset_export_manifest.json':'Selected allowed resource files and licenses, not a complete playable game package.',
'asset_validation.json':'Hash/dimension/frame/license/reference integrity checks.',
'build_manifest.json':'Adapter, schema, seed, URL and selected construction/runtime metadata.',
'repair_report.json':'Bounded correction history and stated budget; shape differs by family.',
'qa_report_initial.json':'Original browser result in adapters that preserve it under this name.',
'qa_report.json':'Latest primary browser result.',
'qa_repair_N.json':'Browser retest after an eligible platformer layout correction.',
'qa_retest_N.json':'Explicit API re-verification result without new model inference.',
'diagnosis.json':'Failed checks and applied/unsupported repair information.',
'outcome.json':'Final state and selected elapsed/verification metadata when adapter writes it.',
'qa_progress.json':'Incremental checks written by certain QA runners.',
'gameplay.png/environment.png/failure.png':'Browser screenshots from particular QA paths, not automated aesthetic scores.',
'agent_trace.jsonl':'V1 chronological JSON-lines trace; not proof of a fleet of autonomous AI agents.',
'game_ir_v1.json/game_ir_v2.json/game_ir_v3.json in v1':'Initial/first-repair/second-repair v1 arena specs; filename counter is not schema version.',
'qa_report_attempt_N.json':'V1 QA results for the initial build and at most two repair rounds.',
}
for k,v in ART.items():atlas += [f'- {k}: {v}']
(OUT/'AETHER_Code_Atlas.md').write_text('\n'.join(atlas),encoding='utf-8')
(ROOT/'tmp/defense/file_purposes.json').write_text(json.dumps({f['path']:purpose(f) for f in inventory},indent=2),encoding='utf-8')
print(json.dumps({'guide_words':len(guide.split()),'atlas_words':len(' '.join(atlas).split()),'indexed_files':len(inventory),'named_symbols':sum(len(f['symbols']) for f in inventory)},indent=2))
