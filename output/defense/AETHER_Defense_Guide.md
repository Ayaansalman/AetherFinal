# AETHER Technical Defense Preparation Guide

Prepared for Muhammad Ayaan Salman and Zain Ul Hassan

60 percent implementation defense on 23 October 2026

Code audit dated 22 October 2026

## How to use this guide tonight

AETHER is a constrained prompt-to-playable-game system. Its strongest defensible contribution is the combination of structured language-model planning, locally implemented game construction and execution, and inspectable verification. The current implementation supports platformers, top-down adventures and survival compositions, and ground or flap arcade runners. The older arena generator remains in the repository. These are different pipelines with different contracts and repair rules.

Learn the explanation before memorizing the wording. A technically convincing defense follows the actual objects and decisions: prompt, intent, typed design, constructed GameIR, browser runtime, QA evidence, and final status. When challenged, name the responsible function and show the corresponding artifact. A precise limitation is a stronger answer than a claim the implementation cannot support.

This guide describes the checked-out implementation, not features that might be added before the presentation. Recheck authentication, comments, sharing and any overnight additions against the demo you actually run. Test results are dated observations, not guarantees for subsequent edits. No document can guarantee a perfect score or anticipate every question; the purpose is to make your explanations accurate and your reasoning transferable.

Use this study order:

1. First 20 minutes: read the opening explanation, architecture, pipeline, and claim boundaries.
2. Next 45 minutes: study GameIR, semantic intent, construction, runtime and QA. Trace one platformer and one adventure on screen.
3. Next 30 minutes: rehearse the failure scenarios, mixed-genre cases, API limits and report corrections.
4. Next 30 minutes: answer the evaluator questions aloud without looking. Your partner should ask follow-up questions.
5. Final 15 minutes: rehearse the demo, verify model configuration without displaying secrets, and keep a clearly labeled saved sample available.

Read the file atlas when you need to locate implementation. Do not try to memorize all file names before understanding the flow. Within this guide, bracketed source IDs such as [S01] refer to the verified source reference table. The companion atlas lists application files and code symbols with line numbers.

## 1 What AETHER is

### A general explanation

AETHER means Autonomous Engine for Text-to-Heuristic Environmental Rendering. A user describes a small 2D game in ordinary language. The system interprets the controls, setting, rules and objectives, asks a hosted language model for structured design data, converts the validated design into a concrete game world, and displays it in the browser. Automated browser checks then inspect real execution and report whether the checked behaviors passed, failed, were approximated, or remain unverified.

Think of a compiler pipeline. Natural language is the source language. Typed intent and design are planning representations. GameIR is the executable data contract. The runtime is the interpreter for that contract. Unlike a general compiler, the natural-language stage is probabilistic and incomplete; local validation constrains what may proceed. AETHER does not compile arbitrary game ideas into arbitrary new programs. It composes mechanics that the implementation already knows how to execute.

### A defensible opening statement

"AETHER lets a non-programmer describe a bounded 2D game and receive a playable browser implementation with evidence about what was built. We use the model for semantic interpretation and design, then our own typed contracts, procedural builders, game controllers and browser tests turn that design into an inspectable result. The important engineering choice is that model output is data rather than executable game code. Our current scope covers platformers, top-down adventures and survival games, and arcade runners, with explicit limits on how those mechanics can be combined."

### Why the project matters

Building a prototype normally requires several kinds of work: setting up an engine, placing a world, implementing controls, connecting objectives, loading art, debugging interactions, and checking whether a player can progress. AETHER reduces that integration burden for small supported games. Potential users include students learning game systems, non-programmers exploring ideas, and designers iterating on early prototypes.

The societal value is a plausible reduction in the skills and setup needed to express an interactive idea. Do not claim measured educational improvement, disability accessibility, employment impact, commercial adoption or cost savings: this repository does not establish them. The current system is a capstone prototype, not a replacement for professional game production. A usability study and held-out generation benchmark would be needed to establish broader benefits.

### The best selling point

Lead with an inspectable, constrained path from intent to runtime evidence. Show a concrete requirement, its representation, the code that constructs it and the browser check that exercises it. For example, "both switches open one door" becomes two trigger IDs, one all-sources link, a solid closed door, a persistent activation record, and a test that the first switch alone cannot open it. That is much stronger than saying "our AI makes games."

The UI is useful, but the core contribution is the trust boundary and integration around the model. A plain API call does not provide world geometry, physics, quest state, dependency validation, asset resolution, restart correctness, failure diagnosis or persisted evidence. [S01, S02, S03, S07, S12]

## 2 Know which version you are defending

### Three API families

| Family | Actual role | Important distinction |
| --- | --- | --- |
| /api/generate/ | Original authenticated mock endpoint | Sleeps for two seconds and returns a fixed blueprint. It is not the current generation engine. |
| /api/v1/games | Implemented older arena pipeline | GameIR 1.0, ArenaScene, 17-check QA family, model-proposed numeric repair. This is the family evaluated by the report's historical 12-prompt benchmark. |
| /api/v2/games | Active Studio generator | Semantic interpretation, genre-specific design and construction, GameIR 2.0/2.1/2.2, specialized browser QA and narrower repair behavior. |

The active frontend is aether-frontend. main.tsx mounts App.tsx. App.tsx sends /, /forge and /studio paths to the lazily loaded Studio. Other routes load LegacyApp. The old Forge component still exists, but /forge is intercepted by the active Studio branch. The separate aether-web directory is a Next.js starter and is not the runtime your current product needs. [S01, S14, S15]

### Current families and contracts

| Runtime family | Schema version | Runtime | What it can represent |
| --- | --- | --- | --- |
| Legacy arena | 1.0 | Phaser ArenaScene | Free 2D movement, five enemy archetypes, four layouts, survival/collection/defeat. |
| Platformer | 2.0 | Phaser PlatformerScene | Run/jump traversal, up to three stages, abilities, hazards, interactions, objectives, dedicated boss arena. |
| Adventure and composed top-down play | 2.1 | Phaser AdventureScene plus AdventureState and optional BehaviorWorld | Areas, inventory, dialogue, ordered quests, doors, regions, optional enemies and typed survival/spawn behavior. |
| Ground runner or flap scroller | 2.2 | RunnerCanvas plus RunnerWorld | Automatic forward distance, fixed-step physics, streamed obstacles, distance/gap scores, finite or endless play. |

The name game_ir_v2.json is a shared artifact filename. It does not mean every contained schema_version equals 2.0. Adventure uses 2.1 and runner uses 2.2. API version, schema version and repair-attempt number are separate concepts. In the old arena pipeline, game_ir_v2.json can also mean the second repaired v1 specification. Context matters. [S04, S05, S06]

### Older arena implementation in technical terms

The v1 planner accepts at most 1200 characters and asks for an envelope containing spec and limitations, while also tolerating a direct spec object. Its schema only allows arena_survival. The runtime uses an 800x600 zero-gravity arena, geometric bodies and theme-specific colors/overlays. Its open/pillars/lanes/maze layouts are authored coordinate patterns, not a procedural maze-carving algorithm. A seed varies entity positions and selected behavior initialization. [S34, S39]

Player movement normalizes input to the configured speed. Before normalization it discards an axis blocked by a world edge, so diagonal wall sliding retains speed on the remaining axis. Space attacks: projectiles auto-aim at the nearest active enemy, move at 400 px/s, expire after 1200 ms and have a 400 ms attack cooldown. Melee is a 70-pixel radial hit with a 500 ms cooldown. avoid_only disables attacks. These arena attacks are different from the current platformer's F/X directional projectiles and its sword-melee limitation.

Chaser pursues directly. Bouncer maintains its configured speed and ricochets. Patroller reverses along its assigned axis at bounds/obstacles. Dasher stalks at 0.4 times base speed for about 2400 ms, pauses for a 400 ms windup while committing to a direction, then lunges at 2.2 times base speed for about 500 ms. Shooter retreats inside 220 px, approaches beyond 340 px, strafes between them and fires a 95 px/s projectile about every 2500 ms. This is hand-written state/steering logic.

Killing an enemy can increment a defeat objective and schedule a same-type respawn after 3000 ms, unless the game has ended. Collection increments score; survive_seconds uses a one-second timer. Ending freezes movement, removes survival/elapsed timers, cancels respawns and clears projectiles. Restart reconstructs the scene from the same spec and resets state. Known-broken test fixtures can deliberately preserve health or cause other faults, so the harness demonstrates that it detects defects rather than only passing ideal cases. [S39]

The v1 worker actually queries the oldest QUEUED non-v2 SQLite row under its separate FIFO worker lock. Its QA subprocess has a 180-second timeout, unlike v2's 240 seconds. Idle survival requires at least 3 seconds; flee survival targets up to 12 seconds, limited by the survival objective where relevant. The flee steering samples candidate headings using a short predictive horizon and assumed player/enemy speeds, not a general optimal pathfinding agent. Those assumptions limit what the survival result proves. [S12, S34]

There are concrete legacy mismatches worth knowing. The v1 schema permits two collectible configurations and its validator sums both, but ArenaScene creates pickups from only the first configuration. A spec whose target relies on the second configuration can therefore pass that supply rule without the runtime instantiating all of it. Its simple random pickup placement also does not implement the adventure builder's protected-path/resource placement guarantees. Do not claim all older layout/collection combinations are formally safe because the report benchmark passed. These limitations do not describe the current adventure inventory implementation. [S35, S39]

## 3 Backbone supporting pillars and presentation

### Backbone

The backbone consists of the contracts and the code that executes them: semantic intent and feasibility, genre design models, deterministic builders, the runtime controllers, and the lifecycle that ties them together. If those components are wrong, a good-looking page cannot make the game correct.

### Supporting pillars

SQLite persistence, event logging, artifact provenance, browser verification, bounded correction, provider resilience and asset integrity support reliability and explainability. They let you distinguish a model failure from a geometry failure, a browser failure or an unsupported request.

### Presentation layer

The landing page, colors, typography, transitions, icons, cards and decorative effects make the product approachable. The Engineering Inspector is more than decoration: it exposes the evidence generated by the backend. Game animation and HUD are partly presentation and partly functional feedback; a warning telegraph affects whether an attack is readable, while a purely decorative background does not change game rules.

### System diagram

```text
React Studio browser
  prompt and mode
      | HTTP POST /api/v2/games
      v
FastAPI route -> SQLite job UUID -> background task -> v2 worker lock
      |
      v
Semantic interpreter -> Intent -> feasibility registry
      |
      v
Genre planner -> typed design -> local dependency guards
      |
      v
Seeded constructor -> concrete GameIR -> static and semantic checks
      |
      +--> JSON artifacts and events on backend disk and SQLite
      |
      v
Browser adapter loads GameIR and registered art
      |
      +--> Phaser platformer / adventure
      +--> custom Canvas runner
      |
      v
Separate Playwright Chromium process -> QA report -> final status
      ^
      | GET /api/v2/games/{id} polling feeds Studio and Inspector
```

There is no WebSocket game-state stream and no server-side multiplayer simulation. Once loaded, the player's game simulation runs locally in that browser. During verification, a different headless browser runs another instance from the same specification; it is not the user's exact live session. [S01, S12, S16, S17, S18]

## 4 Tools and technologies with their actual responsibilities

| Technology | Where it is used | Explain it precisely |
| --- | --- | --- |
| React and TypeScript | Active frontend and legacy screens | React renders the web interface; TypeScript helps check frontend shapes and use of values at build time. It does not perform Python's runtime schema validation. |
| Vite | Frontend development/build | Serves the SPA and proxies /api to the backend in development; creates production bundles. |
| React Router | App.tsx, Studio, LegacyApp | Selects the component for a browser path without a full server-rendered page per game. |
| CSS and Tailwind | studio.css plus existing frontend styling | Style the web UI. The current Studio has its own stylesheet. |
| Lucide, Framer Motion | Icons and selected legacy interactions | Supporting presentation libraries, not game-generation algorithms. |
| Phaser 3 Arcade Physics | Platformer, adventure and legacy arena | Handles canvas/WebGL rendering, scenes, assets, cameras, bodies, collisions, input, tweens and timers. |
| Canvas 2D | RunnerCanvas and ArcadePainter | Runner simulation and drawing use a custom fixed-step world rather than a Phaser scene. |
| Python, FastAPI and Uvicorn | Backend | Uvicorn serves the ASGI app; FastAPI routes requests and validates request models. |
| Pydantic v2 | schemas and planning boundaries | Enforces fields, enum choices, bounds and cross-field validators on untrusted data. |
| httpx | OpenAICompatProvider | Performs synchronous HTTP requests to the configured chat-completions endpoint. |
| Hosted LLM | Backend provider adapter | Interprets prose and produces design JSON. No model training is implemented. |
| SQLite | job_store.py and event_store.py | Persists generation jobs and lifecycle events. JSON artifacts and screenshots also live on disk. |
| Playwright and Chromium | QA services | Run and probe games in a real browser, including keyboard input and disclosed controlled states. |
| pytest and Node test runner | Backend and frontend tests | Test contracts, algorithms and state behavior. These are distinct from the per-game Chromium checks. |
| Zustand | Legacy auth/sidebar stores | Holds legacy UI state; active Studio mainly uses React state and localStorage for recent IDs. |
| Supabase and Motor packages | Installed/declared compatibility dependencies | Package presence does not establish active managed auth or MongoDB storage. Current legacy auth calls local endpoints and database.py is in memory. |

Versions should be read from the installed environment or lockfile, not guessed from a dependency range. package.json requests Phaser ^3.90.0 and React ^19.2.6, for example; those are constraints. The current build printed Vite 8.3.4 even though package.json's lower bound is ^8.0.12. The backend requirements pin FastAPI 0.111.0 and Pydantic 2.7.1. Do not turn declared versions into a claim about every deployed environment.

Framework background: Pydantic documents model-based validation; FastAPI documents post-response BackgroundTasks; Phaser documents Arcade as lightweight rectangle/circle physics; Playwright documents browser automation. The AETHER-specific behavior in this guide comes from local source, not those general framework pages. Official reading links are in the final reference section.

## 5 The complete prompt to game journey

### Step 1 The user enters a prompt

Workspace in Studio.tsx holds prompt, mode, spec, job, activeId, busy, error, inspector selection, restart counter and recent IDs in React state. The textarea has a 3000-character maximum. The Generate button is disabled while busy and when the trimmed prompt has fewer than 10 characters. The live/fixture selector is explicit. A sample button instead loads /fixtures/{name}.json and labels it an offline example; selecting a sample is not a provider completion. [S14]

### Step 2 The browser sends JSON

generate() clears the previous result and posts {prompt, mode} to /api/v2/games. The active Studio uses a local request() helper and relative URLs, not the legacy apiClient.ts. The Vite development proxy forwards /api to http://127.0.0.1:8000 unless AETHER_BACKEND_URL overrides it. The browser serializes the object with JSON.stringify and Content-Type application/json. On a non-success HTTP response, request() extracts detail and throws an Error. [S14, S19]

### Step 3 FastAPI accepts a job

The Generate Pydantic model accepts prompt length 10..3000, mode live or fixture, and an optional seed in 0..4294967295. The route additionally checks stripped prompt length. Invalid bodies normally receive HTTP 422. A valid request receives a server-generated UUID, a persisted QUEUED SQLite row with prompt_version 2.0, and a QUEUED event before processing begins. The response is HTTP 202 with {game_id, status:"QUEUED"}. Acceptance does not mean success. BackgroundTasks schedules run(gid, request) after the response. [S01, S20]

### Step 4 A process-local worker enters the pipeline

run() acquires the module-level asyncio.Lock. Within this v2 process, only one v2 generation or explicit re-verification holds that lock at a time. It is not a Redis/Celery worker or distributed job queue. Each phase updates the row and appends an event. Artifacts are serialized as indented JSON into artifacts/{gid}/ and their names are listed in the job row. Blocking model work and QA subprocess calls are run with asyncio.to_thread so they do not monopolize the event loop. [S01]

The current API surface is small enough to memorize:

| Endpoint | Response and failure behavior |
| --- | --- |
| POST /api/v2/games | 202 with game_id and QUEUED, or request validation 422. It does not wait for generation success. |
| GET /api/v2/games/{gid} | Job metadata, ordered events and registered JSON artifacts; 404 if absent or not a v2 job. |
| GET /api/v2/games/{gid}/spec | Persisted concrete JSON spec; 404 while unavailable or if the ID is not a built v2 job. |
| POST /api/v2/games/{gid}/verify | 202 for a built terminal v2 job; 404 if unavailable; 409 if running or the explicit re-verification limit is reached. |
| GET /api/v1/health | Shared provider/model/key-configured/request-counter health view; its v1 name does not mean Studio uses v1 generation. |

The inherited SQLite attempt/max_attempts fields are not a complete v2 layout-correction counter: that branch records its actual geometry corrections in repair_report.json. Event.result is also a descriptive string rather than a database-enforced state machine; final status and the QA/semantic reports are the stronger evidence, including cases where a final stage helper uses its default result label. Do not derive a guaranteed success from a green-looking event row alone.

### Step 5 Semantic intent is interpreted

interpret(prompt, mode) creates an Intent. In live mode it asks the configured real provider to identify genre, control, central loop, structural information, exclusions, source-grounded requirements and optional typed top-down gameplay or runner constraints. It rejects the mock provider in live mode. In fixture mode it uses explicit deterministic routing rules and returns a fixture provenance record; the fixture Intent is narrower and does not provide the full live requirement analysis. [S02]

### Step 6 Feasibility is checked before design

feasibility() compares interpreted capabilities with the runtime catalog. For example, top-down spawn/attack components require top_down controls, while platform ice and moving platforms require platform controls. Explicit boss shield relationships are rejected because door activation is not boss immunity. A dedicated boss duel combined with a requested traversal puzzle can also be rejected. The report is saved as capability_compatibility.json. This check is deterministic once Intent exists, but a missed or misclassified language requirement can still evade it. [S02]

### Step 7 The selected planner creates a typed design

Runner goes to services.runner, adventure to adventure.plan through adventure_pipeline, and otherwise platformer.plan. The live path normally makes a second logical model completion for the genre design after semantic interpretation. The schema is included in the prompt; the response is still parsed and validated locally. There is no API-enforced response_format JSON schema in the provider payload. It requests JSON through instructions and validates the resulting content itself. [S01, S07, S08, S09]

validated_response() attempts at most two candidates at that boundary: the first and one correction. The correction includes the unchanged original prompt as a prefix, the previous response and exact validation errors, and asks for invalid fields to be corrected while preserving controls and exclusions. An unsuccessful second candidate raises DesignFailure with code DESIGN_INVALID. This is different from the provider's HTTP retry and from world-layout repair. [S03]

### Step 8 Guards and local dependency correction run

Platformer explicit phrase guards can enforce exclusions, requested abilities, registered themes, hazard settings and level count. repair_dependencies() fixes bounded section-index and shared-gate relationships without removing switches. Adventure normalizes supported outdoor return loops, orders prerequisite quests where possible, binds the semantic gameplay object and checks exclusions. Every meaningful normalization should be visible in the saved reports. These are hand-written rules with incomplete language coverage, not a second general-purpose NLP engine. [S07, S08, S10]

### Step 9 The design becomes a concrete world

The selected constructor uses the validated design and a seed. Platformer constructs terrain and entities in world coordinates. Adventure builds tiled areas, protected paths and actor placements. Runner produces a typed stream configuration and generates its course lazily during play. This distinction matters: not every runner obstacle is precomputed by the backend. [S07, S08, S09, S11]

### Step 10 Static and fidelity checks run

Platformers check ballistic route edges, entity support, objective supplies and interaction references. Adventures perform flood-fill reachability and symbolic resource/quest replay. Runner checks typed physics and configuration; more detailed stream constraints are implemented in the frontend generator and tests. Semantic fidelity maps requirements to actual IR witnesses, required counts, exclusions and named runtime checks. Construction alone is not runtime verification. A mandatory missing mechanic can stop the job before the browser stage. [S02, S07, S08, S21]

### Step 11 Assets are resolved and validated

Platformer loads registered Kenney texture roles and checks file hashes. Adventure selects a coherent visual family, maps semantic actor roles to registered assets, validates references and produces a redistribution allowlist. It does not ask the model to invent arbitrary image URLs or generate new sprite sheets. The existing source assets and original procedural components are reused. Runner uses bundled pixel atlases plus original canvas compositions. [S22, S23]

### Step 12 The specification is persisted and displayed

The backend stores spec_json and the game_url /studio/play/{gid}. Studio polls GET /api/v2/games/{gid} approximately one second after each completed non-terminal poll. That endpoint returns the job, events and registered JSON artifacts; Studio finds game_ir_v2.json there and renders it. The /spec endpoint separately exposes the persisted specification, including for QA. The game may become visible before QA finishes or even remain visible for a FAILED job if a constructed IR was saved. Visibility is not a success certificate. [S01, S14]

### Step 13 Browser QA exercises a second instance

browser_report() starts a Python subprocess selecting platformer_qa, adventure_qa, runner_qa, boss_qa or composition_qa. The subprocess launches headless Chromium and opens the actual frontend URL. It checks behavior using real rendering/input/physics plus disclosed test hooks or controlled state. The subprocess has a 240-second bound in v2. A failure to execute or parse its report becomes UNAVAILABLE, not an invented PASS. [S01, S12]

### Step 14 Corrections are limited and final status is decided

The v2 platformer branch can reduce unreachable gaps/elevations and rebuild from the same seed, using one shared maximum of two layout repair attempts across static and eligible browser failures. It does not send arbitrary renderer defects to a code-writing agent. Adventure and runner currently do not automatically repair failed browser QA. Final status considers actual QA, fidelity and coverage, and may be READY, READY_WITH_WARNINGS or FAILED. All paths should be explained with the branch actually used; the old arena's numeric repair is a separate implementation. [S01, S08, S09]

## 6 Data flow and storage in concrete terms

### What crosses each boundary

| Boundary | Payload | What does not happen |
| --- | --- | --- |
| Studio to backend | JSON prompt, selected mode, optional seed supported by API | No model API key is sent from the frontend. |
| Backend to provider | HTTPS chat-completions messages containing instructions, JSON schema and user prompt | No Phaser scene is uploaded for free-form code modification. |
| Provider to backend | Completion envelope; extracted message.content is a text string containing JSON | The text is not executed as JavaScript. |
| Backend to storage | SQLite row/event values; JSON files; QA screenshots | It is not a cloud game-hosting deployment. |
| Backend to Studio | Polled JSON job, events and artifacts; /spec for direct retrieval | There is no real-time streaming of every game-frame state. |
| Asset server to runtime | Static PNGs and registered texture metadata from public/assets | No current AI image-generation stage. |
| Runtime to web UI | Adventure game events can update React HUD state | This does not persist a player's save state to SQLite. |
| QA subprocess to parent | JSON written to stdout plus files on disk | QA does not inspect the user's exact active game session. |

### The two databases

Generation persistence uses aether-backend/data/app.db unless AETHER_DB_PATH overrides it. The games table stores game_id, prompt, status, stage, attempt, max_attempts, model_id, prompt_version, created/updated timestamps, error_code, artifact_paths, limitations, qa_summary, game_url, spec_json and latest_qa_json. JSON lists and dictionaries are stored as text and decoded when read. The events table stores an auto-incrementing ID, game_id, timestamp, stage, result, detail, attempt, rationale and optional diff. Events are retrieved in ID order. [S20, S24]

SQLite enables WAL mode at initialization, uses a connection timeout and busy_timeout, and parameterizes values in its queries. WAL improves reader/writer coexistence; it is not a distributed database or unlimited write parallelism. update_job() constructs column assignments from server-authored keyword names; never expose arbitrary client-controlled column names through it.

database.py is different: an InMemoryDatabase with Motor-like asynchronous collection methods for legacy users, saved_games, likes and comments. Restarting the process loses that platform data and seed_data may repopulate demonstrations. Installed motor and MONGODB_URI in an example environment file do not make those collections persistent MongoDB collections. SQLite job IDs are also not automatically saved-game IDs in the gallery. [S25]

### Local browser state

Studio keeps at most twelve recent job IDs under aether-v2-jobs in localStorage. Those IDs let a browser reopen server-stored jobs; they are not full saved games or accounts. Legacy Zustand auth holds user and token in memory. Runner best score is maintained per spec in a React ref for the mounted component session; it is not a cross-device leaderboard. Adventure inventory and progress live in AdventureState during play; full restart resets them.

### Restart recovery

main.py's lifespan seeds the platform prototype data and marks non-terminal persisted generation jobs FAILED with INTERNAL_ERROR and an "interrupted by restart" event. Completed jobs stay persisted. The system does not resume interrupted v2 execution automatically. The job record is durable, but BackgroundTasks work itself is not a durable work queue. Multiple Uvicorn workers would each have their own process-local lock and could interfere with startup cleanup; the current local single-process deployment should be described honestly. [S15, S20]

## 7 Semantic intent down to the fields

### What Intent contains

Intent separates dimensions instead of inferring every mechanic from a genre label. genre is platformer, adventure, runner or unsupported. control is platform, top_down, auto_jump, flap or unsupported. loop is an explanation. perspective, structure and loops describe view, world structure and activities. arcade carries explicitly requested runner tuning dimensions. gameplay is the optional typed top-down behavior configuration. requirements is the central evidence contract. [S02]

A Requirement carries a quoted source, stable id, meaning, capability, planned/approximated/unsupported status, dependencies, verification description, biomes, optional exact count, scope, mandatory flag and category. category distinguishes mechanic, exclusion and presentation. source must be grounded in the user's actual text. A shortened ordered quote can be expanded to its original sentence or source span; invented synonyms are rejected rather than accepted as a fabricated quote.

normalize_intent() generates a requirement ID from a SHA-256 digest of its position, source and capability. That ID is stable for the recorded interpretation and carried through reports; it is not a universal identity across arbitrary rephrasings or independently regenerated interpretations. It corrects some source-grounded enum mismatches, clears unsupported inferred counts, and filters biome metadata against the quoted language. It does not prove that every requirement in a long paragraph was extracted.

### Mandatory means mandatory within the interpreted contract

Mechanics and exclusions remain mandatory unless the source explicitly says optional or if possible. A presentation wish can be disclosed as a warning, but a missing mandatory mechanic or explicit exclusion violation can fail fidelity. For example, adding enemies to "no combat" is not a harmless artistic deviation. A visual-theme requirement is deliberately treated as an approximation because a theme string and assets cannot prove a subjective mood.

### Two distinct requirement mechanisms

semantic_intent.py uses a model to enumerate meaning and then deterministic normalization, feasibility and fidelity. capabilities.py is an older bounded regex extractor for platformer phrases and their implementation witnesses. The active platformer still uses both. Neither is a trained local classifier. The source explicitly admits that unrecognized wording can need review. Do not claim embeddings, vector search, retrieval-augmented generation, a local transformer, an AST generated from prose, or formal language understanding: none is implemented here. [S02, S21]

### Fidelity versus validation

Schema validation asks whether a value is a legal design. Static validation asks whether its geometry/resources/dependencies are consistent. Fidelity asks whether constructed data preserves the interpreted requirements. Runtime QA asks whether selected behavior actually occurs in a browser. Visual review asks whether the screenshots look appropriate. These are separate questions.

fidelity() checks root genre/control, explicit arcade values, and exact preservation of a supplied semantic gameplay object. It derives witnesses from entities, quests, regions, boss configuration and components. It can check exact counts for switch groups, roles, health, quest pickups or boss patterns. It binds selected requirements to named QA IDs. Missing QA is unverified, not automatically a failed implementation. However, the predicate coverage is finite: a validated_constraint or a passing witness is not a full behavioral proof. depends_on and free-form verification descriptions are not a general executable theorem engine. [S02]

### Requirement statuses you must understand

| Status | Meaning |
| --- | --- |
| planned | The interpreter selected an intended capability; construction has not established it yet. |
| constructed_unverified | A witness exists, but its named runtime evidence is absent. |
| verified | A constructed witness and a matching passing browser check are available. |
| validated_constraint | The implementation checks a structural/exclusion witness without a specific runtime probe. |
| approximated | A supported representation differs from the exact requested mechanic or subjective presentation. |
| unsupported | The interpreted request has no supported implementation. Mandatory core cases fail. |
| failed | Construction or a required runtime check contradicts the requirement. |
| optional_unavailable | An optional or presentation request could not be established. |

The legacy phrase report uses different names such as implemented_verified, implemented_unverified, construction_failed and verification_failed. Inspector can show both reports. Their field names are not interchangeable.

## 8 What deterministic and procedural actually mean

Deterministic means the same relevant input and initial state produce the same result under the same implementation and execution assumptions. Procedural means content is constructed by rules or algorithms. These concepts are compatible: a seeded procedural generator is deterministic with respect to its design and seed.

The model stage is probabilistic. temperature is 0.2, which encourages consistency but does not guarantee identical responses. The geometry constructors and supported mechanic logic are rule-based. A default seed is the integer represented by the first eight hexadecimal digits of SHA-256(prompt), unless an explicit API seed is supplied. That is a 32-bit deterministic seed; different prompts can theoretically collide. The seed is not a cryptographic guarantee of unique games.

For platformer geometry, random.Random(seed) varies bounded platform lengths. Adventure uses random.Random(seed + area_index * 7919). Platformer campaign children use seed + stage * 7919 modulo 2^32. Runner and top-down BehaviorWorld use a 32-bit linear congruential generator with state = (1664525 * state + 1013904223) modulo 2^32. Legacy arena uses a different Mulberry32-style generator. [S07, S11, S17, S26]

"The same prompt always makes the same game" is too strong: a fresh live design can differ before seeded construction starts. The accurate claim is that a fixed validated design and seed reproduce the same construction or stream under the same code. Replaying a captured model decision avoids a fresh inference; that is not the same experiment as asking the live model again.

Deterministic decisions also do not mean cross-browser bit-for-bit game trajectories. Phaser physics, timing, input events and rendering can vary with runtime conditions. Runner's fixed 120 Hz integrator improves repeatability, but input timing still matters. Never say that seeding makes the player actions irrelevant or proves the game is completable.

## 9 Platformer construction in detail

### Design is not yet a level

GameDesign describes intent at a higher level: title, premise, theme, difficulty, objective, abilities, checkpoints, movement/hazard settings, sections, optional level designs, interactions, objectives and boss. Section has kind, length, elevation, gap, enemies, hazards, encounter, ai and challenge. A normal design contains 5..14 sections. section.length is 4..10 tiles, gap 1..3 and elevation -1..2; positive elevation climbs because screen y increases downward. Level count is 1..3. [S04]

The model does not provide arbitrary tilemaps or scripts in this branch. construct() turns those bounded sections into geometry. The initial platform is eight tiles wide. Tile size is 36 world pixels. start_y = max(14, 4 + 2 * section_count) reserves height for ascent. Each section adds a gap, updates height, chooses a bounded seeded length, and appends a main static platform. Slippery designs cap gaps at two tiles. Precision challenges shorten platforms; combat challenges reserve wider platforms. [S07]

### Entity assembly

If collectibles are enabled, the builder places crystals at safe section offsets, with different vertical lifts for selected topology. It adds ordinary enemies near 40 percent of a section's width, away from narrow landing/departure edges. Icicles are added on alternating sections when enabled; mixed trigger mode alternates proximity and timer behavior. Timed machinery appears on selected sections. Spikes are the section hazard when the other global hazard types are not active. Checkpoints are placed on earlier stable platforms before selected challenges.

Moving platforms and exploration shelves are elevated optional routes. The main route remains static and independently traversable. This is intentional for conservative reachability, but it limits the claim: a switch enabling an optional platform does not establish a mandatory switch-controlled pit crossing. Some factory prompts therefore produce an approximation warning. [S07, S10]

An exit is placed on the last main platform. collect_and_exit requires ceil(0.6 * main-route crystal count), not every optional crystal. reach_exit needs zero crystals. objective_consistent checks supplies, and objective_on_main_route prevents success from requiring inaccessible optional pickups. Goals can add other conditions in conjunction with reaching the exit.

### Interaction compilation

compile_interactions() assigns stable scoped entity IDs such as L1_switch_... or L1_trigger_0. It maps a zero-based section index to a concrete main platform, adds a switch or plate there, and adds a door on a later section. Multiple interactions with the same gate identifier share one door and an all-sources link. Distinct gates get distinct doors. A projectile trigger requires player_attack=projectile. A switch may also reference moving platform activation_sources or machinery disabled_by fields. All references must resolve. [S10]

The runtime Gameplay.emit() records an event only once, then checks all or any source conditions. Opening a door disables its physical body and changes presentation. Plates are latched: leaving a pressed plate does not undo activation. This is not a momentary weighted pressure simulation. A door's existence is also reflected in unlock objectives so an optional route cannot silently bypass the logical puzzle.

### Objectives and campaign progress

compile_goals() resolves design selectors into actual entity IDs. A defeat goal can select a behavior such as turret. count=0 means all matching targets; a positive count must be achievable. survive and time_limit use seconds, while other goals count matching recorded IDs. Conditions are combined, not randomly selected alternatives. A deadline and survival wait must be compatible; a route must have at least a simple minimum travel-time allowance.

For multiple levels, each LevelDesign can override campaign defaults. Explicit false and empty lists matter; they must not be replaced with defaults merely because they are false-like. resolveLevel() filters only null/undefined values. Each level is built with its derived seed; campaign goals reference unique IDs across levels. Exiting a stage can carry aggregate gameplay progress and elapsed campaign time, while level collectibles, health and checkpoint reset for the next scene. Whole-game restart returns to level zero. [S04, S10, S16]

## 10 Platformer physics and runtime execution

### Scene lifecycle and rendering

PlatformerCanvas dynamically imports Phaser and PlatformerScene, creates a 960x540 game using Phaser.AUTO, enables pixelArt, Scale.FIT and Arcade Physics, and passes spec into the scene. AUTO lets Phaser choose the available renderer; it does not mean the language model chooses WebGL. The React effect destroys the Phaser game and removes listeners on cleanup, which matters under StrictMode and when switching specs or restarting. [S16]

Scene init resets health, crystals, spawn, checkpoint, movement memory, enemy arrays, triggers, projectiles and state. preload loads registered spritesheets and backgrounds. create constructs tilemaps, physics bodies, sprites, overlap/collider relationships, input bindings, camera bounds, HUD and test hooks. update advances movement, enemy states, hazards, objectives and presentation each frame. Physics and rendering are not one Python call per frame; they execute in the browser.

Source terrain sprites use 18-pixel frames scaled by two to match 36-pixel world tiles. Terrain collision bodies, player body dimensions, sprite origins and texture scale are different concerns. A sprite's transparent frame area is not necessarily its collision box. The game viewport can follow a much larger world; 960x540 is the visible logical canvas, not the entire generated level.

### Movement numbers you can defend

Default player speed is 250 px/s, upward jump magnitude 490 px/s and gravity 1100 px/s^2. Normal horizontal acceleration is 1900 and drag is 2000; slippery movement uses acceleration 700 and drag 180. Coyote time is 100 ms after leaving ground; jump buffering keeps an input for 120 ms before a valid jump. Double jump allows a second airborne jump when equipped. A dash runs for about 150 ms at 620 px/s, with max horizontal velocity 650 and a 700 ms cooldown; during the dash the scene sets horizontal velocity and suppresses vertical movement. [S04, S16]

Coyote time and buffering are two different usability mechanisms. Coyote time accepts a slightly late jump after an edge. Buffering accepts a slightly early press before landing. Neither is machine learning or a physics engine feature that appears automatically; the scene's timestamps and checks implement them.

### Route reachability calculation

Let J be positive jump magnitude, g positive gravity, h the rise of the next platform and v the run speed. For a launch from the origin, vertical displacement upward is J*t - 0.5*g*t^2. Solving for arrival at height h gives discriminant D = J^2 - 2*g*h. If D < 0, that height is unreachable with this jump. The descending arrival time is t = (J + sqrt(D))/g.

The backend compares required horizontal distance with 0.85 * v * t. Required distance is the tile gap converted to pixels plus 36 pixels for launch/landing margins. The 0.85 factor is a control safety margin. With defaults, maximum continuous-height rise is J^2/(2g) = about 109.1 px; same-height flight is about 0.891 s, and 85 percent of full-speed horizontal travel is about 189.3 px. A three-tile gap plus 36-pixel margin is 144 px at equal height. A two-tile rise reduces safe horizontal travel to about 149.9 px. [S07]

This is a conservative ballistic estimate, not a proof of an entire hostile level. It assumes a launch speed and abstracts acceleration, collision details, moving geometry, enemy interference and user skill. That is why the browser also tests actual jumps and observed landings. Optional moving routes do not form the mandatory static route used by the estimator.

### Combat and health

Ordinary platformer combat supports stomping or a projectile mode. A player projectile has a 350 ms cooldown, horizontal speed 460 px/s and a 1600 ms lifetime. Ordinary enemy damage has hurt/recovery handling; platformer player damage has 1200 ms invulnerability and knockback. Falling below the world costs health and respawns at the current spawn/checkpoint if still alive. A checkpoint is an in-session respawn position, not a disk save. [S16]

The ordinary enemy roles are patrol, chase, shooter, turret and ambusher. They are hand-written finite-state behavior, not neural enemies. Patrol stays within a platform lane. Chase responds locally within range. Shooter can reposition, telegraph, fire and recover; turret stays anchored; ambusher winds up and commits to a bounded lunge. These are different names from the older arena's chaser, bouncer, patroller, dasher and shooter.

### Hazards and motion

Icicles cycle waiting -> warning -> falling -> spent -> waiting, with a 450 ms warning and configured proximity/timer trigger and cooldown. Actual collision marks spent. Machinery is active for roughly half its period unless a linked switch disables it. Moving platforms follow bounded sine or ping-pong offsets on a configured axis. Their velocity is computed using the actual Arcade world-step duration, avoiding render-frame feedback amplification. Activation sources can leave them stationary until triggered. [S16, S27]

## 11 Boss encounters and their hard boundaries

A boss is a specialized platformer encounter, not a universal boss-generation language. construct_arena() replaces traversal construction with a bounded single arena, one designated enemy and a boss_defeat goal. It grants projectile combat, creates no ordinary enemies or pickups, and does not require an exit. Arena width is seeded from 28, 30 or 32 tiles. The player has five health in this constructor. [S28]

BossEncounter bounds health to 4..30, telegraph to 500..1500 ms and cooldown to 900..4000 ms. Patterns must include distinct charge and volley, with optional slam. The state machine alternates the configured pattern list through recover/idle, windup and attack. Charge moves toward a committed direction; volley emits a central shot and two angled shots; slam emits two low shockwaves in opposite directions. Below half health, cooldown is multiplied by 0.7 and attacks can become faster. The runtime draws a health bar and explicit warnings. [S04, S27]

Boss artwork includes existing procedural textures/poses and effects; it is not a newly AI-authored character animation set. "Sword melee" is represented by projectile combat as a disclosed approximation. The v2 platformer has no true sword-hitbox melee system. The old arena's melee attack mode does not imply the boss adapter supports it.

The following are not currently supported by this composition: a switch that removes boss damage immunity, a traversal stage followed by this dedicated boss arena while preserving all prior mechanics, or arbitrary combined boss systems. feasibility() explicitly rejects boss_shield and certain traversal/boss combinations. A good response is: "The individual traversal and boss mechanics exist, but their requested dependency is not implemented in the current adapter, so we reject that combination instead of deleting the shield or puzzle."

## 12 Adventure generation and map assembly

### Design vocabulary

AdventureDesign specifies 1..3 areas, up to 32 actors and 16 sequential quests, a theme, art_style, combat flag and optional Gameplay. Areas choose village, forest, ruins, dungeon or cave environment and auto/open/chambers/cover/woodland layout. Up to eight rectangular biome regions can exist within an area. Actors include npc, item, door, switch, enemy, landmark and treasure. IDs are constrained lowercase identifiers. Actors refer to areas and optional region IDs; the model does not assign arbitrary coordinates. [S05]

Quest types are talk, collect, deliver, explore, defeat, activate and unlock. Each targets an existing actor of the correct kind. A collect goal needs sufficient pickup quantity; a delivery needs actual inventory item IDs and quantities. Doors require existing item IDs or switch actor IDs. Every quest-mode area needs an objective, and quest order must follow forward-only area progression. At most one sealed door is supported per area. [S05]

### Spatial grammar

build_area() creates a 48x32 logical tile grid, which becomes 1536x1024 pixels at 32 pixels per tile. It distinguishes solid border/walls, walkable floor/path, decoration and building modules. It first establishes geometry, then places actors and protects their approaches, and only later adds trees/decorations. protected and used sets stop later decoration from overwriting reserved movement space or stacking actors too close together. The grammar is reusable but bounded, not arbitrary free-form terrain synthesis. [S11]

Outdoor quest maps use a settlement/trailhead and connected woodland clearings. Village building slots are seeded and paths connect homes to the hub. Dungeon maps use seeded room centers and a fixed family of connected graph edges, with a sealed destination region when needed. Survival maps choose open fields, distributed cover, connected chamber passages or woodland obstacles, rather than being forced into the same healer-quest map. Prompt terms can choose a layout only when the model leaves layout=auto.

Actor placement uses role, quest order and requested region. Items with quantity greater than one are distributed as separate pickup instances. A named region can constrain the final relic's placement. A sealed final chamber reserves space, places prerequisites outside, later objectives inside, and carves corridors around the chamber so the key is not accidentally behind its own door. A requested final chamber region must be at least 7x7 tiles for the supported room construction.

### Connectivity and resources

validate_world() first flood-fills walkable tiles from the spawn using a queue and four-neighbor adjacency. In graph terms each traversable tile is a vertex and adjacent tiles are edges; BFS is O(V+E), and on a rectangular four-neighbor grid E is proportional to V. It verifies actor, pickup and exit destinations are reachable under its tile model. That first check alone does not model a locked door, so it then performs an ordered symbolic quest replay with unopened doors blocked. [S08]

The replay tracks picked actors, inventory quantities, activated switches and unlocked doors. It checks whether each next objective is reachable with current resources, whether a pickup was already consumed, whether delivery supplies exist, and whether a door's prerequisites are available before unlocking. Successful delivery subtracts quantities. Keys used for door checks are retained; they are not automatically consumed. prior_ok ensures a later valid-looking goal does not hide an earlier failed dependency.

This still abstracts actual body sizes, enemy pressure and exact collision timing. Runtime browser tests complement it. Reusable flood-fill and symbolic replay are substantive coding effort because they enforce constraints a JSON schema alone cannot express.

### Return quests and ordering repair

Area portals are forward-only. A healer in area zero with herbs in area one and a required return to area zero would contradict that structure. normalize_outdoor_return() can merge a supported all-outdoor delivery loop into one connected area and records the change. It does not claim general bidirectional world travel. repair_quest_order() can perform a stable topological order of same-area item/switch prerequisites. Missing resources and cycles remain errors; arbitrary cross-area return problems are not magically solved. [S08, S10]

## 13 Adventure runtime state and interaction

AdventureCanvas creates a 960x540 Phaser game with gravity zero. AdventureScene renders the tilemap, buildings, trees, NPCs, pickups, doors, switches, enemies, exit marker, objectives, dialogue and HUD. It receives the resolved visual family and uses authored directional animations. applyAsset() aligns sprite origin and body offsets so padded artwork still collides at its feet. Art scale is not a substitute for a correctly sized physics body. [S18, S23]

AdventureState contains inventory counts; collected counts per actor; removed pickup-instance IDs; activated, unlocked, defeated, talked and explored sets; completed quest flags; current area; health; won/lost flags. It is deliberately independent of Phaser, allowing pure state tests. Set membership and removed IDs prevent duplicate collection or repeated event credit. [S29]

settle() checks the current sequential quest and can advance through already-earned events. If a player picks up an herb before the collection quest becomes active, the recorded pickup remains available; the herb is not lost simply because the quest order changed. NPC interaction records talking, selects greeting/active/completed dialogue, and handles delivery only when the current target matches. A multi-item delivery verifies the whole set before subtracting any quantity, so partial failure does not consume half the required items.

A door interaction checks inventory and activated switches. On success it records unlocked state and disables the actual collision body. An unopened door blocks movement and projectiles. At an area exit, canLeave() requires this area's goals to be complete. A transition restarts the scene with the same AdventureState; a full R restart creates fresh state. Final exit only wins when the sequence is complete. Dialogue is authored in model design data; there is no live NPC chat inference during play. [S18, S29]

Movement normalizes the WASD/arrow vector and scales it to 155 px/s, preventing faster diagonal travel. A local slippery biome blends velocity toward the target using 1-exp(-min(delta,50)/500); it affects only the selected region, with later overlapping regions taking priority. Snowy appearance does not automatically mean slippery physics. [S18, S30]

Static adventure enemies have bounded local pursuit/patrol logic. Composed enemies use their typed archetype. Neither system implements global pathfinding through the entire dungeon. Player projectiles travel along the facing direction at 360 px/s, with a roughly 260 ms attack interval and 1200 ms lifetime. combat enables hostile interactions; gameplay.player_attack separately controls whether the player receives a weapon in composed play. A dodge-only survival game can have enemies while the player has no attack.

Adventure pauses physics when its game loses focus or while dialogue is open, and stops relevant progression after win/loss. Its score is simulation time while the behavior scheduler advances, not necessarily wall-clock time spent with the tab unfocused. Platformer focus handling is different: it resets controls and acceleration but does not identically pause the whole simulation. Runner advances only while its canvas is focused. Do not say all families have identical pause semantics. [S16, S17, S18]

## 14 Composed top-down survival behavior

Gameplay is an optional typed component contract in schemas/gameplay.py. It defines health 1..20, invulnerability 250..2000 ms, whether player attacks exist, outcome quests/endless/survive, optional survival duration 5..600 s, scoring, up to eight enemy archetypes and up to four spawn rules. Non-quest compositions currently require one connected area. A finite survival duration is required exactly when outcome=survive; endless uses null, not zero. [S31]

EnemyArchetype selects chase, shooter or patrol with bounded speed and health. Only a shooter has an AttackSequence. An attack sequence specifies interval, exact shot count, windup, projectile speed and after=despawn or repeat. Windup must fit within its interval. SpawnRule references existing archetype IDs, interval, max_alive and safe radius. Every declared archetype must be referenced. The total live enemy budget must not exceed 64, and the schema estimates a projectile concurrency budget capped at 240. [S31]

BehaviorWorld uses its own deterministic scheduler and seeded random choices. On each eligible spawn tick it chooses a safe candidate position and uniformly chooses one referenced archetype. It checks distance from the current player and other live enemies. If the cap is reached or no valid position exists, the spawn is deferred/skipped for that interval; it does not accumulate a huge backlog of spawn debt. A circular event history keeps only the most recent 100 events. [S26]

For shooters, the scheduler emits windup, increments exact shot counters at scheduled times, emits each projectile event, and either removes the source after its final shot or repeats the sequence. Destroying a shooter does not instantly erase bullets already emitted. AdventureScene creates real Phaser sprites/projectiles from these events, caps live hostile shots, and gives them a 6000 ms lifetime. Safe spawn positions are connected clear 3x3 neighborhoods, not arbitrary coordinates in a wall. The scheduler itself does not implement collision resolution; Phaser owns physical movement/collision.

This is a good answer to "what if the user mixes genres?": some combinations are composed within one existing control family. Top-down exploration, regions, combat, spawning and survival can share AdventureScene. That does not imply arbitrary side-scroller/top-down switching or multiplayer support. Component compatibility is a more precise claim than unlimited genre mixing.

## 15 Runner and flap generation

### An important architectural exception

RunnerCanvas uses Canvas 2D drawing and RunnerWorld simulation, not Phaser Arcade Physics. React still mounts it in the same Studio. RunnerIR has schema_version 2.2 and includes mode ground/flap, theme, player, difficulty, progression, challenge motifs, exclusions, endless/finite configuration, movement parameters, scoring and unsupported requests. [S06, S09, S17]

RunnerDesign fills omitted tuning from easy/medium/hard/extreme profiles. A supplied model tuning value is preserved rather than overwritten just because it differs from the named profile. For example, an old saved extreme spec may start at 340 px/s while today's extreme default starts at 390. Stable progression sets acceleration to zero. Flap forces gap scoring. Contradictory exclusions and impossible physics configurations are rejected. Do not promise literal human-perceived difficulty from a profile label alone.

### Fixed-step simulation

requestAnimationFrame supplies rendering timestamps. tick() accumulates time, clamps a frame's contribution to 0.1 s, and advances simulation in 1/120 s steps. step() increments elapsed time, computes speed, advances distance, applies gravity to velocity, advances y, checks landing and collisions, updates score, removes old obstacles and populates ahead. This semi-implicit integration first updates velocity then position. It is a custom simulation with deterministic state tests. [S17]

Ground action uses a 100 ms jump buffer and only starts a jump from a grounded state. Flap action resets vertical velocity to a negative impulse even in mid-air. In ground mode the player sits at screen x=180 while world distance grows; in flap mode obstacle gates contain an opening around a center. A 14 px player radius participates in collision checks. Distance score is floor(distance/10), while flap awards one point per passed gate using a passed flag. A finite course wins after finish_distance; endless play continues until loss.

### Procedural challenge phrases

ChallengeStream chooses from a shuffled bag of allowed motifs, avoiding immediate motif repetition when possible and inserting recovery phrases. Ground motifs include single, rhythm, escalation, mixed and recovery. Flap motifs include single, alternating, ascending, descending, corridor and recovery. Motifs vary count, obstacle family, width, height, gate center and spacing. The generator keeps an ahead window and removes obstacles behind the player, so memory does not grow with total distance. [S32]

For ground courses, jumpEnvelope() computes apex, flight and a safe clearance window. Obstacle widths use the lower-speed jump travel bound and separation uses a conservative upper-speed estimate. This avoids making obstacles too wide at low speed or too close together at high speed. speedBound() uses a distance-based acceleration bound and an extra margin; it is a construction heuristic, not a universal proof of all speed schedules.

For flap courses, reachableGate() performs a bounded beam search. At roughly 1/30 s action choices it branches flap/no-flap, integrates four smaller substeps, rejects out-of-bounds or gate-colliding states, discretizes position/velocity and retains at most 64 candidate states. It tests at the minimum and maximum configured speeds and carries surviving states into the next gate rather than teleporting to a fresh center. If no witnesses survive, up to seven local attempts add transit time and reduce the vertical transition. If it still fails, construction throws; it does not shrink the player collider and claim success. [S32]

Passing that bounded search is useful evidence, not an exhaustive mathematical proof for all continuous intermediate speeds and all control timings. The beam can discard viable paths; endpoint sampling has limits. Human playtesting and browser checks remain necessary.

### Drawing and restart

ArcadePainter selects coherent theme assets, draws background parallax, ground, player poses, obstacles and feedback. RunnerWorld owns state; ArcadePainter owns presentation. R or an action after death restarts; the toolbar remount restores canvas focus so Space works immediately. Inputs in editable fields are ignored. The session best is separate from the current score. No model calls occur during running or restarting. [S17, S33]

## 16 Asset handling and visual consistency

The active platformer uses public/assets/registry.json, texture roles, backgrounds and file hashes. Ice, icicles, relics, exits and some effects also use original procedural geometry in source. Adventure uses public/assets/adventure/catalog.json, a semantic catalog of packs, terrain roles, character frames, animation directions, collision-body offsets, source paths, checksums, license files and redistribution eligibility. [S22, S23]

choose_art() defaults to Ninja Adventure. Prompt/design can request Tiny RPG Forest, but that family cannot supply all village/interior/NPC/door needs. In those cases the resolver switches the entire game to the complete Ninja family and records why. It does not randomly mix incompatible art families or silently add mechanics to fit a texture. Kenney Tiny is a legacy-compatible option. Selection is based on supported roles and rules, not a trained aesthetic model.

Asset integrity checks verify actual bytes with SHA-256, dimensions, frame divisibility, animation frame ranges, required references, pack/style coherence and bundled license presence. These checks detect corrupted or missing expected resources; they do not prove beauty, absence of every malicious image, legal analysis beyond the registered metadata, or that an image depicts the requested mood.

redistribution_manifest() confines paths to the registered adventure artwork directory, verifies hashes and includes only selected resources and license files. That allowlist is preparation for controlled resource exports. It is not a complete implemented "download standalone game ZIP" product. The current game URL depends on the local app and stored spec. [S22]

## 17 QA and what it actually establishes

### Four different kinds of verification

1. Contract and algorithm tests: pytest and Node tests check pure logic and service behavior.
2. Build/static checks: TypeScript, Vite and ESLint catch different classes of errors in frontend source.
3. Per-game browser checks: Playwright runs the actual game against a particular generated or saved spec.
4. Human review: screenshots and actual play assess appearance, clarity, feel and enjoyment.

Do not add these numbers together into one accuracy metric. A passing unit suite does not prove every future prompt succeeds. A QA PASS does not prove that every omitted language requirement was understood.

### QA dispatch

| Family | QA service | Typical evidence |
| --- | --- | --- |
| Legacy arena | qa_runner.py | Canvas/hook, movement/speed, attacks, HUD, win/loss, restart, idle and flee survival. |
| Ordinary platformer | platformer_qa.py | Assets, movement, jumps/landing, required route edges, selected mechanics, collection/checkpoint, victory/loss/restart. |
| Objective/component platformer | gameplay_qa.py called from platformer_qa | Triggers, solid doors, goals, projectiles, enemies, progression and campaign behavior. |
| Boss | boss_qa.py | Arena uniqueness, charge/volley/slam, phase speed-up, health, damage, victory and restart. |
| Adventure | adventure_qa.py | Zero-gravity movement, art/animation, dialogue, inventory, doors, ordered quest completion, transition/restart. |
| Top-down survival composition | composition_qa.py | Natural spawn scheduler, safe spawning, roles, shot counts/intervals, damage, survival score, stop/restart. |
| Runner | runner_qa.py | Real input, death/retry, toolbar focus, editable isolation, scoring/collision, bounded stream and runtime exceptions. |

The number of checks depends on the requested features and branch. "Every generated game runs exactly 17 checks" is an old arena statement, not a current universal contract. [S12]

### Controlled state is not cheating when disclosed accurately

Platformer route tests place the player at isolated launch positions, then use actual keyboard motion, jumping, gravity and observed landings. Other checks teleport into a pickup or hazard to exercise actual overlap handling. Boss QA controls attack clock/position and final HP in isolated probes; real projectiles and collisions still produce the observed result. Adventure quest checks use controlled positions and actual interaction input. Runner tests directly prepare collision/scoring states and accelerate stream generation.

These probes test specific mechanisms efficiently. They do not establish a full autonomous playthrough, optimal human strategy, uninterrupted survival from spawn, or a fair difficulty curve. A test hook is not always read-only: current test hooks explicitly expose controlled actions. Platformer/adventure test controls are gated by ?test=1; RunnerCanvas currently exposes window.__runner without the same query gate. That is a current hardening gap, not an access-control feature. [S12, S16, S17, S18]

### Test coverage is branch-specific

When uses_components(spec) is true, platformer_qa delegates to the specialized gameplay verifier and returns its report. Do not assume every ordinary platformer probe also runs on that branch. A missing named check can leave a semantic requirement constructed_unverified even when other checks pass. Duplicate named checks are combined conservatively in fidelity: a failing occurrence must not be hidden by a later passing occurrence.

### Functional success does not prove fun

The project checks specific mechanical properties and reports its scope. "Playable" in the historical benchmark means the defined critical checks passed. It is not a measured fun score, an aesthetic rating, zero-bug certification or proof against all possible softlocks. The strongest answer is to define your operational metric and then identify its limits.

## 18 What happens when QA fails

### Legacy arena repair

The v1 orchestrator reads failed critical checks and their patchable flags. A non-patchable runtime failure ends FAILED with QA_FAILED and a needs-developer explanation. If all failed critical checks are patchable and the budget remains, the repair service asks the model for a GameIRPatch with only numeric controls such as player speed/health, enemy count/speed multiplier, objective target and difficulty. Unknown keys are rejected. Values are clamped, the full spec is revalidated, and no-op proposals are rejected. At most two repair rounds and three QA runs occur. [S34, S35]

This is parameter repair, not source-code repair. It cannot fix an event listener, invent a renderer, alter arbitrary genre code or solve missing mechanics. It is the loop discussed in the old report's numeric-repair section and benchmark.

### Current platformer repair

The v2 platformer first validates its constructed route. On failure it can reduce each section's gap by one, bounded below by one, and reduce elevation to at most one, rebuild using the same seed and revalidate. Static attempts share the two-repair budget with later browser route repair. If browser QA fails and every failed critical check is mandatory_route_edges, the branch can set gaps to one and limit rise, rebuild and retest. It does not perform balancing patches for every failure. [S01]

If the failure is in renderer behavior, asset loading, objectives, input, enemy logic or a different critical check, that route-only browser correction does not apply. The diagnosis records failures and the job ends FAILED. Do not say "any QA failure goes to our AI agent and gets fixed." Current v2 repair is mostly deterministic bounded layout/dependency correction, with one model correction at typed planning boundaries.

### Adventure and runner failures

Adventure's pipeline saves its world validation, reports, QA and diagnosis. A failed runtime or mandatory semantic requirement leads to FAILED; runtime repair attempts remain zero. Runner similarly records a report and ends FAILED on QA/fidelity failure. Runner's local obstacle-generation repair is a frontend construction mechanism, not an API QA repair loop. One bounded model correction can still occur at planning validation in either family. [S08, S09, S32]

### Explicit re-verification

POST /api/v2/games/{gid}/verify requires a built v2 spec and a terminal job, rejects a job already running, allows at most three explicit re-verifications and uses the same worker lock. It reruns browser QA without a new model call and stores qa_retest_N.json. This is useful when the frontend was unavailable or after a developer fixes the runtime. It is not a request to redesign the game. Original reports remain available. [S01]

## 19 Failure handling beyond QA

### Unsupported or mixed requests

An unsupported genre can fail after semantic interpretation. A capability/control conflict or boss_shield can fail feasibility before the designer call. A mandatory unsupported mechanic can fail semantic fidelity. Some limited visual or mechanical approximations remain visible as warnings. The old v1 planner may adapt requests into arena survival with disclosures; do not assume the active v2 follows that same adaptation rule.

Semantic interpretation can still omit an unfamiliar phrase or misclassify it. The current implementation constrains identified requirements; it does not guarantee all possible prose is recognized. If the evaluator invents an edge case outside the enumerated vocabulary, acknowledge the uncertainty and describe the artifacts used to diagnose it.

### The model returns invalid JSON or contradictory fields

decode() removes a leading/trailing JSON code fence and uses json.loads. A non-object, invalid enum, unknown field in a closed contract or inconsistent reference fails. validated_response permits one correction with errors. If both fail, DESIGN_INVALID ends the job. The original candidates and diagnostics are recorded where supported. The model is not trusted just because the HTTP request succeeded. [S03]

### Provider errors and usage limits

OpenAICompatProvider uses httpx and a configured endpoint ending /chat/completions. It sends model, system/user messages and temperature 0.2. The API key is attached as a Bearer header on the backend. The normal current path has one interpretation completion and one design completion, but validation corrections, empty-content retries, HTTP retries and fallbacks can increase actual HTTP request count. Two logical stages do not mean exactly two billable requests. [S36]

| Provider outcome | Current behavior |
| --- | --- |
| Timeout | Retry once after about one second; if still failing, try the next configured model or raise MODEL_TIMEOUT. |
| HTTP 503 | Retry once using the backoff list; then configured fallback or MODEL_HTTP_ERROR. |
| HTTP 429 with quota/billing/daily wording | Do not repeatedly retry the same model; try a configured fallback or fail. |
| HTTP 429 with a recognized temporary retry hint | Wait up to 65 seconds, retry that model once, then fallback/fail if it persists. |
| Other non-200 | Can try the next configured model; fails if no usable fallback remains. |
| HTTP 200 but missing/empty content | One additional request with max_tokens=16384; otherwise MODEL_OUTPUT_INVALID. |
| Malformed response envelope | Parsing/extraction error is surfaced; successful status alone is insufficient. |

The code is not a general exponential-backoff-with-jitter implementation, despite an older limitations document saying so. It contains a bounded backoff list and specific retry branches; no random jitter appears in this provider. The 429 classifier broadly treats text containing "quota" as exhausted, so a temporary quota message can be classified conservatively. Header parsing accepts numeric delays rather than every possible Retry-After date format. Be precise about actual behavior instead of promising perfect provider-error classification. [S36]

Fallback names are configured through MODEL_FALLBACKS; an empty chain provides no alternative. A process-global active model remembers a fallback across later requests in that process. This is a fallback to another model, not an automatic silent switch to fixture. Live interpretation/design explicitly reject the mock provider. A saved sample remains available separately without claiming it was freshly generated.

When the provider is unavailable, the existing browser game can continue because inference is not in the frame loop. A new live generation fails with a recorded error. Do not promise that the code can bypass account-wide billing exhaustion, guarantee a free provider, or predict a fixed RPM allowance: quotas depend on the actual account and model.

### API calls arriving out of order

The pipeline awaits interpretation before design and construction before QA. It does not intentionally issue those dependent model stages in parallel. Each v2 job has a UUID, artifact directory and persisted row. V2 generation and explicit verification are serialized by their process-local lock. Event rows have monotonic database IDs for presentation order. These are the main ordering mechanisms. [S01, S24]

Studio schedules the next poll only after the current one finishes, and its effect cleanup ignores an old job response after activeId changes. Its busy flag and disabled UI reduce accidental duplicate submission. This is not general exactly-once execution: there is no idempotency key on POST, no global distributed lock and no durable v2 restart resumption. A client can submit duplicates directly. Old v1 and v2 use separate locks, so one claim of global serial execution across every endpoint would be false.

### Backend or browser unavailable

If polling fails, Studio displays a backend connection error and stops its current polling chain; it does not keep retrying forever. Reloading/reopening the saved ID can recover visibility of a server-side job. If browser QA cannot complete, browser_report returns UNAVAILABLE with zero checks and an error type. Current finalization can mark a constructed game READY_WITH_WARNINGS when evidence is unavailable rather than claiming READY. Some missing coverage paths can still cause failure; branch details matter. "READY_WITH_WARNINGS" must never be presented as fully verified.

### A spec exists but the result is FAILED

The Inspector can retain rejected construction and QA evidence, and Studio may display that spec. Explain: "The preview demonstrates the current construction, but the final state is FAILED because the required checks did not pass." It is not legitimate to hide the red status and call the same preview a verified success.

## 20 Security and deployment facts you must not confuse

The model API key is used only by the backend provider and should not appear in public artifacts or browser requests. Current v2 exception handling avoids persisting raw provider messages that could echo credentials. Registered asset paths and artifact filenames are confined when read. JSON-only designs and closed core schemas reduce the chance that arbitrary code enters the runtime. None of this means prompt injection or all web threats are solved. A model can still make a semantically wrong design within an allowed schema. [S01, S36]

The current active v2 endpoints are public local-demo endpoints. They do not require authentication, bind generation jobs to a user, implement per-user quotas or provide multi-tenant artifact authorization. CORS is configured for localhost/127.0.0.1 on ports 5173 and 3000, not an implemented cloud production policy. A Vite development proxy is not production hosting. A real deployment must serve the SPA routes/assets, connect /api to the backend and provide reliable browser-QA access to the frontend.

The audit also confirmed that Git tracks aether-backend/.env. Its values were not reproduced in this guide. Therefore the report's claim that the backend environment file is excluded from version control is not valid for this checkout. If real credentials were committed, they require review and rotation before sharing the repository; changing .gitignore alone would not remove earlier committed copies. Tracked venv/node_modules/build artifacts also must not be counted as team-authored game-engine code.

Legacy registration/login currently hashes passwords with unsalted SHA-256 and issues local HS256 JWTs with 72-hour expiry. get_current_user verifies them using PyJWT; it does not establish that Supabase is the active issuer. The default development secret exists in source. Auth state is held in memory, and the account data store is also in memory. Treat that as prototype auth requiring hardening, not production-grade credential security. Do not claim one-hour Supabase token refresh, salted password hashing, persistent MongoDB users or an admin system unless you separately implement and verify them. [S25, S37]

A package dependency is not an integration. requirements.txt includes python-jose and supabase, while current auth source imports jwt from PyJWT. The environment used in this audit contains what it needs, but a fresh-install dependency audit is still appropriate. There is no active Mongoose layer in this Python backend. Avoid copying the report's Mongoose injection-prevention statement into the presentation.

## 21 What the current verification results mean

### Checks performed during this audit

| Check | Observed result on 22 October 2026 | Scope |
| --- | --- | --- |
| Backend pytest tests directory | 315 passed, 2 dependency deprecation warnings, 53.43 s | Current local suite; not a fresh provider reliability benchmark. |
| Frontend production build | Passed TypeScript and Vite | Build printed a Phaser bundle-size advisory; this is not a build failure. |
| Frontend ESLint | Passed | Static rules, not runtime completeness. |
| All six frontend test files through Node | 38 passed | State, mechanics, runner geometry and regressions. |
| Forest saved sample Chromium QA | PASS with 18 checks | Real browser with controlled launch/interaction states. |
| Village saved sample Chromium QA | PASS with 17 checks | Movement, art, quest/state interactions and restart on a saved fixture. |
| Auto-runner saved sample Chromium QA | PASS with 10 checks | Input, focus, scoring/collision and bounded stream on a saved fixture. |

No fresh external-model generation was run for this preparation audit. Fresh browser samples and historical captured/replayed decisions must be labeled accordingly. New browser QA output is stored under tmp/defense/qa-forest, qa-village and qa-runner for traceability.

### Historical report benchmark

The report's 12-prompt result belongs to the older arena pipeline. Run D reports 12/12 completed, first-valid 12/12, Playable@1 9/12, Playable@3 12/12, repair 3/3, 18 model requests and median end-to-end latency about 47,020.5 ms. Playable@1 means the defined critical QA passed on the first tested build; Playable@3 allows the initial build plus at most two repairs. The difference is three prompts, not proof of universal repair reliability.

Those prompts were development cases, including cases used for tuning. The suite is small, not a held-out production sample, and cannot establish a 100 percent success rate for today's multi-genre pipeline or a general claim that one model is superior. The report itself acknowledges preliminary evidence. State this clearly if an evaluator asks about experimental validity. [S38]

The same stored Run D summary reports objective_match_rate as 6/7 on applicable cases. Therefore even that run's 12/12 QA-playable result is not evidence of perfect prompt fidelity. Different metrics have different denominators and answer different questions.

Recent iteration evidence includes captured-design replays, fixture tests, recovered live decisions and some failed fresh generations. A recovered result after a code fix or saved interpretation is not a clean new generation success. docs/ITERATION10_RESULTS.md explicitly records initial fresh failures and recovery conditions. Never pool those categories into an invented denominator.

### Metrics worth proposing next

For future evaluation: use held-out prompts stratified by family and difficulty, repeated generations per prompt, independent human fidelity judgments, explicit unsupported-request cases, separate provider versus construction versus runtime failures, latency percentiles, actual request/token/cost accounting and human playability/usability assessment. This is a proposed evaluation improvement, not work already demonstrated by the current suite.

## 22 Report correction sheet

The attached PDF has 107 PDF pages, with printed chapter pages offset by its front matter. The locators below use PDF page numbers so you can find them reliably. The report is a historical snapshot and is internally inconsistent in places. Explain the implementation change; do not argue that a statement must be true because it is printed in the report.

| Report claim or section | What to say about the current code |
| --- | --- |
| Abstract PDF p3 and conclusion p103 describe one arena family, 17 checks and 137 tests | Historically scoped. Today the active v2 supports multiple families with specialized QA; this audit ran 315 backend and 38 frontend tests. |
| Future work PDF p103 proposes adding a platformer/lane-runner | Platformer, adventure and arcade runner adapters now exist. Their composition limits still need disclosure. |
| Methodology PDF p75 describes numeric GameIRPatch repair | True for v1 arena. Current v2 platformer route repair and planning corrections follow different rules. |
| Security PDF p77 says Supabase issues one-hour tokens with automatic refresh | Current Auth.tsx uses local register/login endpoints; backend issues 72-hour local JWTs. |
| Security/API table PDF p78 lists MongoDB Atlas and Mongoose | Current platform collections are an in-memory Python imitation; generation jobs/events are SQLite. No active Mongoose layer. |
| PDF p78 says CORS accepts a deployed Vercel origin | main.py currently allows localhost/127.0.0.1 development origins. |
| PDF p75 calls the test hook read-only | Current QA uses controlled actions and states; some are explicitly mutable. Explain those probes honestly. |
| Earlier architecture talks about training autonomous models | Implementation and PDF p77 clarify that no model is trained/fine-tuned. The work is orchestration, representation, construction and verification. |
| PDF p76 discusses a separate QA self-healing agent track | Do not present arbitrary code-repair integration as implemented. Current source shows bounded corrections and specialized QA, with needs-developer failures. |
| Platform screens, likes/comments/sharing described as platform features | Legacy components/routes exist, but the active Studio generation flow is not automatically integrated with persisted user libraries/social storage. |
| Requirements imply every request is guaranteed a terminal outcome | Designed error handling exists, but BackgroundTasks is not crash-resumable; restart cleanup marks interrupted jobs failed. Absolute production liveness is not established. |

Some older repository documents are also stale: CODEBASE_MAP.md describes a 30 percent mock-only baseline, LIMITATIONS.md describes the arena-only phase, and MODULE_OWNERSHIP.md contains placeholders and paths not matching today's structure. Use the current source references and atlas rather than memorizing those old maps. The PDF's local-deployment section around pp89-90 is closer to the actual legacy storage setup than its security chapter.

## 23 Demonstrate coding effort with concrete evidence

### The answer to this is just an API wrapper

"The API supplies semantic and design data, but the model does not run our game. Our implementation defines what a legal game is, constructs playable geometry, resolves prerequisites and assets, executes controllers and state machines, and verifies behavior in a real browser. If I replace the provider with a captured valid design, all those services still run. If I remove our builders and runtime, the same model response is only JSON and produces no playable game."

Do not deny the model's contribution. It performs significant language interpretation and design selection. The engineering contribution is managing that untrusted output and turning it into a bounded executable system with evidence. No-code for the user does not mean no code in the implementation.

### A code tour that makes effort visible

1. Show semantic_intent.py: Intent, source-grounded requirements, capability catalog and fidelity.
2. Show schemas/platformer.py or adventure.py: a cross-field validator catching a switch behind its door or a missing quest target.
3. Show services/gameplay.py and design_repair.py: IDs, links, shared gates and prerequisite corrections.
4. Show platformer.construct() and validate_route(): geometry and the ballistic inequality.
5. Show adventure_world.build_area() and adventure.validate_world(): protected paths, placement, flood-fill and symbolic inventory replay.
6. Show PlatformerScene/AdventureState/BehaviorWorld: actual controls, state, collisions, scheduling and restart.
7. Show ChallengeStream: bounded seeded motif generation and flap reachability search.
8. Show QA and Inspector: the exact requirement's browser evidence and any limitation.

This is evidence of implementation responsibility, not proof that one specific teammate personally wrote each line. The repository's ownership document has placeholders. Both of you should agree on a truthful contribution summary based on actual work and be able to explain shared integration. Do not invent personal authorship, training work or original asset creation.

### Extensibility effort

Adding a mechanic requires changes across the boundary: define the typed configuration, implement runtime behavior, implement construction/reference rules, add feasibility and fidelity witnesses, create QA probes and regression tests, and disclose unsupported combinations. A new prompt sentence alone cannot add a mechanic the runtime lacks. That is a good design tradeoff: less unconstrained novelty in exchange for inspectable behavior and bounded failure.

## 24 Demo plan and recovery

### A useful short demo sequence

Open /studio and explain live versus fixture. Select a supported prompt with clear controls and a small objective. Generate only if the configured provider is available and you have enough time. Point out accepted/queued, planning, construction/validation and browser testing. The exact stage list varies by family. Show the final status before playing, and then perform one representative mechanic and restart.

Open Inspector and connect one source requirement to semantic_intent.json, game_design.json, game_ir_v2.json, validation.json and qa_report.json. For a two-switch factory example, explicitly state the optional-route/machinery approximation if present. For an adventure, demonstrate early pickup retention or a locked door needing both key and switch. For a runner, show Space/tap and quick restart, then explain the custom fixed-step stream.

### Pre-presentation checks

- Keep the frontend at 127.0.0.1:5173 and backend at 127.0.0.1:8000, or ensure AETHER_FRONTEND_URL and the proxy agree.
- Check /api/v1/health for provider/model and key-configured boolean without exposing credentials. A health response does not prove remaining quota or a successful completion.
- Avoid multiple backend instances and hot reload restarts during a generation.
- Confirm the Playwright Chromium install and actual browser QA before presenting a live result as verified.
- Keep one completed live job ID and clearly labeled fixture/sample available; confirm their local artifacts still exist.
- Open relevant code/artifact tabs before the defense. Do not navigate through node_modules looking for your contribution.
- If overnight auth/social changes are added, test that active Studio job IDs, ownership, save/publish actions and persistent storage actually connect. A visible button alone does not establish an integrated feature.

### Failure recovery wording

If the provider fails: "The provider request failed and the recorded status shows why. Here is a previously generated result, clearly identified as saved, so I can demonstrate the construction/runtime and QA evidence separately."

If QA fails: "This constructed result did not pass the required checks. The system preserves the failed evidence; only the supported repair class can run automatically. Here is the failed check and the responsible subsystem."

If a request is unsupported: "That requested relationship is outside the current adapter's contract. The system reports it rather than silently changing the requested game. This supported variation demonstrates the implemented mechanics."

If you are unsure: "I do not want to overstate that behavior. The responsible function is X; I can show the current condition and explain its limit." A calm, evidence-based correction is better than improvising another unsupported claim.

## 25 Evaluator question bank with defensible answers

### A Purpose contribution and scope

**1 What is the actual research or engineering problem here**

Turning a language-model response into a running game requires more than text generation. Our problem is controlling the interface between uncertain language interpretation and a bounded executable game system, then checking the resulting behavior. We address it with typed representations, deterministic construction, trusted runtimes and browser evidence. We have not proved that this approach is globally novel or superior to every commercial tool.

**2 Why not just ask a chatbot to write an HTML game**

That can produce useful prototypes, but it also leaves arbitrary code, integration and correctness to the user. Our approach chooses reuse and verification: a valid configuration runs through implemented controllers and builders, with inspectable reports. The tradeoff is that unsupported mechanics cannot be invented on demand. [S01, S04]

**3 If I remove the LLM what remains**

The schemas, geometry constructors, asset resolver, runtime, QA, persistence and fixture mode remain. You lose the flexible natural-language interpretation/design stage. A fixed valid design still produces a game; a fixed prompt only gets the narrower deterministic fixture interpretation.

**4 Did you train your own AI model**

No. We call a hosted model through a provider adapter. Our work includes prompt/schema design, validation, construction, runtime logic and evaluation. Training/fine-tuning is not part of this implementation.

**5 What is your strongest demonstration of original engineering effort**

Trace a shared-gate requirement from prompt source through typed links into a solid door and its QA. Or show route reachability, quest resource replay and runner flap search. Those are concrete algorithms and integration work outside the API call. Personal authorship should match the team's actual contribution record.

**6 Why should society need another game generator**

It can lower setup and programming barriers for small interactive prototypes and learning. The specific value of this prototype is its transparent constraints and verification, not an unsupported claim that society cannot function without it. User studies are still needed to measure impact.

**7 Can it generate any game**

No. It selects among implemented 2D control families and composes supported components. Multiplayer, 3D, arbitrary scripting, complex crafting and unsupported cross-family dependencies are outside the current scope.

**8 Are the games just templates**

They use reusable grammars and components, with design-selected settings, objectives, interactions and seeded geometry. This gives bounded variety rather than arbitrary source-code generation. Some map structures are intentionally fixed families; I would not claim every game has wholly novel topology. [S07, S11, S32]

### B Intent representation and planning

**9 Which function parses intent in today's active path**

services.semantic_intent.interpret(). It creates Intent using the real provider in live mode, then normalizes and validates the requirements. capabilities.extract_requirements() is a separate platformer phrase guard. services.planner.plan_game() belongs to the older v1 arena pipeline. [S02, S21, S34]

**10 How do you know the model did not invent a requirement**

Each semantic requirement needs a source quote grounded in the prompt. Normalization filters unsupported inferred counts/biomes, and local validation rejects ungrounded source text after at most one correction. This reduces invention but does not guarantee the model extracted every important sentence.

**11 A legal JSON object can still describe an impossible game correct**

Correct. Parsing and field validation are only the first layer. Cross-reference validators, route/resource checks, semantic fidelity and browser QA address additional layers. No single schema can prove all gameplay properties.

**12 Are you using structured outputs from the API**

We request JSON through a system prompt containing the JSON schema and validate locally. The current provider payload has model, messages and temperature; it does not send a response_format strict schema. Therefore local parsing and correction are essential. [S36]

**13 Why separate Intent design and GameIR**

Intent preserves user-facing constraints, design chooses supported components and high-level structure, and GameIR contains concrete runtime data such as positions, targets and resolved assets. Keeping these separate makes a loss of meaning between stages diagnosable.

**14 If the designer disagrees with the interpreter which wins**

The semantic contract is treated as requirement authority. Runner binds explicit arcade values/control, adventure binds a supplied gameplay object and checks exclusions, and fidelity checks the construction afterward. Local guards can still be imperfect, so we preserve candidates and reports rather than assuming authority alone guarantees correctness.

**15 What does a stable requirement ID mean**

It identifies a requirement within the saved interpretation and survives report updates/reverification. It is generated from its position/source/capability. It is not a universal ID for the same meaning across every different prompt or model response.

**16 What happens if the user says make it relaxing but also extremely hard**

The interpreter and designer must choose a supported representation or expose the contradiction, and typed constraints still apply. Subjective adjectives cannot be mechanically certified. The current system does not have a formal ambiguity-resolution dialogue, so I would not promise it always asks a clarifying question.

**17 How many model calls happen per generation**

Normally two logical completions in live v2: interpretation and genre design. Each validation boundary permits one correction; transport errors, empty content and configured fallbacks may cause more HTTP requests. Fixture mode makes no model calls. [S02, S03, S36]

**18 Is temperature 0.2 deterministic**

No. It reduces sampling variability but does not guarantee identical model output. Deterministic construction begins with a fixed validated design and seed, not necessarily with a fresh natural-language request.

### C Construction and mechanics

**19 Exactly how is a platformer assembled**

The builder converts 5..14 bounded sections into a static main route, adds seeded width variation and entities, compiles interactions/goals into IDs, places an exit, builds optional routes and validates jumps, references and objective supplies. The Phaser scene then turns that data into tilemap layers, sprites, bodies, colliders, controls and HUD. [S07, S16]

**20 What proves a jump is reachable**

Static checking solves the ballistic arrival time and compares the gap plus margin with 85 percent of speed times flight. Browser QA then tests actual keyboard jumps and observed landings for selected route edges. Those are evidence under assumptions, not an exhaustive proof of full human completion. [S07, S12]

**21 Why use a seed**

It lets us reproduce geometry or a streamed course from the same validated design, making debugging and before/after repair comparison meaningful. It does not make model planning deterministic or guarantee every browser frame is identical.

**22 Are moving platforms required to finish the current main route**

Generally no: they are optional alternate paths and the static main route remains independently reachable. A switch can enable their motion, but exclusive switch-dependent pit traversal is an approximation, not a completed feature. [S07]

**23 How do two switches open exactly one gate**

Interactions with the same gate ID compile into one door link with two source IDs and condition=all. Gameplay records activation once and opens the door only when both sources are active; the collision body is disabled and unlock progress is recorded. [S10, S27]

**24 What if the model places the switch behind its own door**

The local dependency repair can relocate bounded section indices before validation and records before/after fields. The schema and subsequent world checks still reject unresolved invalid references/cycles. We do not remove the switch to make the job pass. [S10]

**25 How are quests represented and advanced**

They are an ordered list of typed goals referencing actors. AdventureState records actual events in counts/sets and settle() advances eligible current goals. Delivery requires an interaction with the correct NPC and enough inventory, including the full set for multi-item delivery. [S29]

**26 What if I collect an item before receiving the quest**

The pickup is recorded by instance and actor, inventory increases once, and settle() later recognizes the earlier event. It is not lost just because the goal was not yet active. [S29]

**27 How do you prevent a key from being locked behind its own door**

Placement reserves prerequisite and post-door zones, and ordered resource/reachability replay treats unopened door cells as blocked. It checks the prerequisite exists on the reachable side before unlocking. Runtime tests check the actual solid door and interaction.

**28 Is there real NPC AI dialogue during play**

No live inference. NPC dialogue is planned text with greeting/active/completed states. The runtime chooses the appropriate lines from game state. This is deterministic interaction, not an unrestricted conversational agent.

**29 Is the enemy AI machine learning**

No. It is local steering, finite-state decisions and timed attack scheduling. Chasers do not implement global dungeon pathfinding. The language model selects/configures behavior but does not decide every enemy frame.

**30 How can you guarantee exactly three shots then despawn**

AttackSequence includes shots and interval_ms. BehaviorWorld increments a shot counter at scheduled timestamps, emits each shot, then removes the source at the configured count when after=despawn. Tests inspect the natural scheduler's events, and the scene creates actual projectiles. [S26, S31]

**31 What if there is no safe enemy spawn position**

The scheduler skips/defer that interval after checking cap, clearance, distance from player and other enemies. It does not place the enemy in a wall or catch up with a large burst of overdue spawns. [S26]

**32 How is the runner different from a platformer with right held down**

It has a separate automatic-distance world, fixed-step integrator, ahead-window obstacle stream, grounded jump/flap controllers, score rules and Canvas painter. The backend passes a stream configuration rather than a finite list of every future obstacle. [S17, S32]

**33 Why fixed 120 Hz simulation for the runner**

It reduces dependence of integration on render frame duration and lets tests use the same step. Rendering remains requestAnimationFrame. Time is accumulated/clamped, so this does not mean the display must refresh at 120 Hz.

**34 How do you avoid impossible flap gates**

The bounded beam search carries position/velocity witnesses through gates at the configured low/high speeds. Failed candidates get more spacing and a smaller vertical transition, up to a bounded number of attempts. It can still have false negatives and does not prove every continuous speed case. [S32]

**35 Where do the graphics come from**

Registered bundled art families with license metadata, plus procedural components/effects in source. Adventure selects semantically appropriate resources from a coherent catalog. The model does not generate images or arbitrary asset URLs in this pipeline. [S22]

**36 Can I request a sword boss fight**

The current boss adapter uses projectile combat and discloses sword melee as an approximation. It supports charge/volley/optional slam in one arena. A true sword hitbox and switch-controlled damage shield are not implemented.

### D QA failures and reliability

**37 Your QA teleports the player so how can you call it playable**

Our operational evidence is specific functional probes: real physics/input/collisions with controlled setup. Teleporting isolates mechanisms and route edges; it does not prove autonomous end-to-end completion. We disclose that scope and need human playtesting for whole-game difficulty and enjoyment.

**38 If all tests pass can the game still be bad**

Yes. Tests cover specified properties, not every possible play path or aesthetic quality. A passing runtime report can coexist with a warning about prompt approximation or subjective art, and human review remains necessary.

**39 What exactly happens when QA fails today**

The report and diagnosis are persisted. Current platformers repair only eligible route geometry within a two-attempt shared budget; adventure/runner do not automatically patch browser failures. The older arena can request numeric patches for patchable checks. A runtime bug needing code changes fails for a developer. [S01, S08, S09, S34]

**40 Can the repair agent change JavaScript or relax the test to pass**

The implemented arena repair returns an allowlisted numeric patch; current v2 corrections also remain bounded. The automated repair is not allowed to rewrite runtime code or lower the test definition. Developer changes are a separate process that should be reverified.

**41 What is the difference between retry repair and fallback**

A retry repeats a failed transport request or asks for a corrected invalid candidate. Repair changes supported data after diagnosed inconsistency/QA. Fallback selects another configured model after provider trouble. Fixture mode is a separate offline path, not an undisclosed success fallback.

**42 What if Gemini quota is exhausted**

The provider classifies the 429. Exhausted quota avoids repeated same-model retries; a configured alternate can be tried. If there is no usable fallback the job fails honestly. I can demonstrate a saved result separately without calling it fresh generation.

**43 Do you have exponential backoff with jitter**

Not as a general implemented policy. The current provider has bounded retry branches and a backoff list with no random jitter. I would describe the exact timeout, 503 and 429 behavior instead of repeating the old documentation's stronger wording. [S36]

**44 What if responses arrive out of order**

Dependent stages await one another, jobs have UUIDs, events are read by database ID and v2 work is serialized in one process. Studio polls sequentially and ignores disposed-effect results. This is not distributed exactly-once processing; duplicate POSTs and separate v1/v2 locks remain limitations.

**45 What if the backend restarts while building**

Persisted rows remain. Startup marks non-terminal jobs failed as interrupted and writes an event. It does not resume the Python task. Completed spec/artifact data can still be reopened. [S20]

**46 If QA cannot run do you show a success anyway**

The report becomes UNAVAILABLE. A constructed game may receive READY_WITH_WARNINGS when no hard requirement failed, but it is not reported as verified READY. The Inspector must show that runtime verification did not complete. [S01]

**47 Why not keep retrying until the model succeeds**

That would make time/cost unpredictable and can hide unsatisfied constraints. We bound candidate corrections and repair classes, retain failure evidence and stop when the system cannot support or verify the request.

**48 Can a failed game still appear on screen**

Yes. Studio displays saved GameIR even before the final status, including rejected construction retained for diagnosis. The final status and evidence determine what is verified; canvas visibility alone does not.

### E Data UI and architecture

**49 Which database do you actually use**

SQLite for generation jobs/events, filesystem JSON/screenshots for artifacts, and an in-memory Motor-like store for legacy accounts/social data. Those are separate stores. I would not claim live MongoDB persistence. [S20, S24, S25]

**50 Is FastAPI BackgroundTasks a production queue**

No. It schedules post-response work in the serving process. We add SQLite records and a local lock, but it is not durable execution or distributed scheduling. A production design would need a proper external worker/queue and ownership/locking strategy.

**51 Does the game run on your Python server**

The browser runs Phaser or custom runner simulation. Python plans, constructs, persists and verifies. QA launches another browser instance. There is no server-authoritative multiplayer loop.

**52 How does React draw the game**

React mounts the game container/canvas and manages web UI state. Phaser builds sprites/tilemaps and handles its scenes; the runner's painter draws Canvas 2D frames. React is not rerendering every physics sprite each simulation tick. [S16, S17, S18]

**53 How does the UI know generation progress**

It polls the v2 inspection endpoint, reads persisted job/events/artifacts and displays the latest stage and detail. There is no socket progress feed or made-up percentage tied to a timer in the active path. [S14]

**54 Why does a game continue without model calls**

The validated data and assets are enough for the runtime. Movement, enemies, collisions, quest state, scoring and restart are implemented locally. The provider is not in the game-frame loop.

**55 Do users save actual gameplay progress**

Not in the active persisted generation store. It stores designs/jobs, not a user's current inventory and position. Checkpoints and adventure state are in-session. Recent localStorage IDs reopen generated worlds, not a server-side player save.

**56 Can two different users access each other's jobs**

Current v2 endpoints are public local-demo endpoints without per-user ownership checks. UUIDs are identifiers, not authorization. Multi-tenant privacy is pending hardening and integration, not solved by the current auth prototype.

**57 Is the auth system Supabase**

The current legacy screen calls our local auth endpoints and local JWT functions. A Supabase client file/package exists, but it is not evidence of the active login path. The report's managed-auth description does not match today's implementation. [S37]

**58 Is your password hashing production safe**

The current code uses unsalted SHA-256, so I would not claim production password security. It is a prototype mechanism requiring a dedicated password-hashing or managed-auth solution before deployment.

### F Mixed requests and difficult examples

**59 What if I ask for a platformer mixed with a dungeon RPG**

The interpreter must select a control family and supported capabilities. A platformer can use a dungeon theme and interactions, but it does not gain AdventureState's full quest/inventory system merely from the word RPG. Unsupported required relationships should fail or be explicitly approximated; arbitrary hybrid runtime switching is not implemented.

**60 What if I want forest and ice in the same level**

A top-down adventure can have rectangular biome regions inside one area, with later nested regions taking priority and slippery physics only where configured. A platformer's stage themes are different; do not promise that the same biome-region system exists in every adapter. [S05, S30]

**61 What if I want exploration combat and survival together**

Supported combinations can use AdventureScene and typed Gameplay; top-down view does not force quests or inventory. Non-quest survival uses one connected area with explicit health, spawns, attacks and outcome. Compatibility/contract checks still restrict the combination.

**62 What if I request no enemies but also defeat every guard**

Those requirements conflict. The system's interpreted contract and validators should reject inconsistent behavior rather than satisfying only one silently. Coverage is bounded, so I would inspect the intent and fidelity rather than promise perfect contradiction detection for every wording.

**63 What if I request a boss shield unlocked by three switches after a traversal level**

That exact dependency is unsupported now. The feasibility layer identifies boss_shield and dedicated-arena composition limits. Separate switches/doors, platform traversal and boss attacks exist, but their existence does not implement that combined request. [S02]

**64 What if I request an endless runner with no obstacles at all**

RunnerDesign requires at least one permitted obstacle family, and a flap survival game cannot exclude its defining gap passages. A contradictory configuration is rejected rather than returned as a normal verified challenge. [S06]

**65 What if the model omits a difficult mechanic from its requirement list**

The later checks cannot fully verify a requirement they never received. Phrase guards catch some explicit omissions, but general completeness remains a limitation. A future improvement is independent requirement-completeness evaluation on held-out prompts. I would not call the current parser infallible.

**66 What if art is missing after the game is already built**

Registered hash/reference validation should catch expected missing files before publication to QA, and browser asset checks catch load errors. The job records a failure/unverified result rather than treating missing textures as aesthetic success. Runtime/network conditions can still change after verification.

### G Evaluation honesty and future work

**67 You say 100 percent success where is the evidence**

The historical arena Run D reached Playable@3 on 12/12 development prompts under its defined critical checks. That is a small scoped observation, not a universal success probability or the current multi-genre success rate. Current audit tests and samples are reported separately. [S38]

**68 Why is Playable at three better than first build**

It shows some initial failures were recoverable within a bounded repair budget in that experiment. It does not show the repair generalizes to unseen genres or runtime code defects, and the development-set tuning limits causal conclusions.

**69 Your report says 137 tests why are there now more**

The report was written against an older snapshot. This audit ran the current backend suite and observed 315 passes, plus 38 frontend behavior tests. Counts should be dated and tied to commands, not copied forward as timeless claims.

**70 Why did you not compare against every competing product**

The repository does not provide a controlled head-to-head study. We can explain our architecture and observed properties, but claims of being first, best or superior need a separate current comparison and comparable evaluation.

**71 What does 60 percent mean if so much is implemented**

It is a capstone milestone label, not a measured ratio of lines completed. The current generator is substantial, while persistent platform integration, hardened auth/deployment, broader composition and stronger held-out evaluation remain incomplete. Present the actual deliverables rather than inventing a numeric completion formula.

**72 What would you build next**

First close the active Studio's ownership/persistent-save/social integration gaps and improve deployment reliability. Then expand held-out evaluation, address unsupported mechanic relationships and strengthen requirement coverage. Priorities should match the team's committed final scope.

**73 What is the largest remaining technical risk**

The probabilistic interpretation boundary can miss or distort prose before deterministic checks know what to verify. There are also runtime composition limits and local-process operational limits. The reports make these diagnosable, but do not eliminate them.

**74 How would you add multiplayer**

It is not a schema flag alone. It needs synchronization, authoritative state/ownership, network protocol, conflict/timing handling and a different QA/security model. Current local deterministic simulation does not provide that infrastructure.

**75 How would you add a new weapon safely**

Define configuration/bounds and compatibility, implement runtime collision/damage, update the builder and asset roles, add fidelity witnesses and browser/unit tests, then allow the planner to select it. A prompt instruction without those pieces is not an implementation.

**76 What did each teammate personally do**

Answer from your real work history: name the modules or integration/testing you actually owned, explain one implementation decision and show a concrete change or artifact. Both should understand the shared pipeline. The existing placeholder ownership sheet cannot substantiate personal claims.

## 26 Debugging questions by symptom

| Symptom | First place to inspect | Likely boundary to explain |
| --- | --- | --- |
| Generate rejects immediately | Studio prompt length; FastAPI 422 detail | Request contract, not provider quota. |
| Stays queued | Worker lock, process health, pending work | Local execution scheduling. |
| Fails in interpretation | semantic_intent provenance and design_validation | JSON/source/enum/control mismatch or provider. |
| Fails before design for shield or hybrid | capability_compatibility.json | Unsupported relationship. |
| Invalid switch indices | model_design, design_normalization, schema validator | Dependency correction and cross-reference rules. |
| Route fails | validation route details; repair_report | Geometry/ballistic assumptions. |
| Quest impossible | validation missing_resources and prior_objectives_valid | Resource supply/order/reachability. |
| Blank or broken art | asset_validation, selected assets, network errors | Catalog/path/hash/frame/load boundary. |
| Canvas visible but job failed | final events, QA and semantic report | Preview is not success evidence. |
| Browser QA unavailable | frontend URL, Chromium install, subprocess report | Verification infrastructure, not a fake pass. |
| Keyboard does nothing | Game focus and editable isolation; scene input | Family-specific focus behavior. |
| Runner restart pauses | RunnerCanvas focus restoration | DOM focus after remount. |
| Old job link not found | SQLite path, UUID, prompt_version | Local persisted job identity. |
| Auth disappears after refresh/restart | Zustand memory; InMemoryDatabase | Prototype session/data persistence. |
| Share button exists but generated world absent | Active Studio to saved_games mapping | Missing platform integration, not the generator. |

## 27 Facts to memorize and claims to avoid

### Facts

- Active application: aether-frontend React/Vite, active generation route /api/v2/games.
- Current input: 10..3000 characters, explicit live/fixture mode, optional 32-bit seed.
- Normal live stages: semantic interpretation and genre design, then local construction and browser verification.
- Contracts: arena 1.0, platformer 2.0, adventure 2.1, runner 2.2.
- Viewport: 960x540 for current families; world dimensions may be larger.
- Platform tiles: 36 pixels; adventure tiles: 32 pixels on a 48x32 map.
- Model output is data, not dynamically executed source code.
- Generation persistence is SQLite plus artifact files; legacy platform storage is in memory.
- Current v2 repair is limited and family-specific; v1 numeric repair is separate.
- 315 backend and 38 frontend tests passed in this audit; fresh provider reliability was not remeasured.

### Avoid these claims

- Any game, any genre or any mix of mechanics.
- Every game is exactly 17 tests and guaranteed fun.
- The LLM writes the entire runtime or controls enemies during play.
- We trained Gemini, implemented a local transformer, or use RAG without corresponding code.
- Same prompt always means the identical live-generated game.
- Every failed QA is automatically fixed, including JavaScript bugs.
- Every request always survives server crashes and resumes.
- MongoDB/Supabase/Mongoose are active because their names appear in requirements or the report.
- A hidden UUID is authorization, a localhost URL is public deployment, or an export manifest is a standalone game download.
- Saved samples, captured-decision replays and fresh live completions are the same evidence category.
- A perfect score or universally flawless generation is established by a small test suite.

## 28 Source references and deeper reading

The source references below are generated from the checked-out files and symbol locations. Line numbers describe this audit snapshot and can change after edits. The code atlas gives a broader file and symbol inventory. The attached report is a historical source for the discrepancy and evaluation discussion, not the authority for current runtime behavior.

**S01**
- aether-backend/routes/platformer.py - Generate line 31, run line 43, generate line 203, inspect line 214, spec line 229, reverify_job line 236, reverify line 279

**S02**
- aether-backend/services/semantic_intent.py - Requirement line 7, Intent line 79, normalize_intent line 23, interpret line 100, planner_catalog line 207, feasibility line 222, fidelity line 241

**S03**
- aether-backend/services/design_validation.py - DesignFailure line 8, decode line 15, validated_response line 19

**S04**
- aether-backend/schemas/platformer.py - BossEncounter line 10, GameDesign line 119, LevelIR line 209, PlatformerIR line 264

**S05**
- aether-backend/schemas/adventure.py - AdventureDesign line 63, AdventureIR line 151, BiomeRegion line 18

**S06**
- aether-backend/schemas/runner.py - RunnerDesign line 23, RunnerIR line 81

**S07**
- aether-backend/services/platformer.py - plan line 103, construct line 191, validate_route line 281, enforce_explicit_requirements line 310, progression_specs line 19

**S08**
- aether-backend/services/adventure.py - plan line 102, construct line 236, validate_world line 251, enforce_requirements line 187, normalize_outdoor_return line 83
- aether-backend/services/adventure_pipeline.py - run_adventure line 9

**S09**
- aether-backend/services/runner.py - plan line 5, construct line 50, run_runner line 53

**S10**
- aether-backend/services/gameplay.py - compose_intent line 9, compile_goals line 62, compile_interactions line 73, validate_gameplay line 112
- aether-backend/services/design_repair.py - repair_dependencies line 9, repair_quest_order line 59

**S11**
- aether-backend/services/adventure_world.py - build_area line 12

**S12**
- aether-backend/services/platformer_qa.py - run_browser_qa line 7
- aether-backend/services/adventure_qa.py - run_browser_qa line 7
- aether-backend/services/runner_qa.py - run_browser_qa line 5
- aether-backend/services/boss_qa.py - run_browser_qa line 5
- aether-backend/services/composition_qa.py - run_browser_qa line 8
- aether-backend/services/gameplay_qa.py - uses_components line 8, verify_gameplay line 14
- aether-backend/services/qa_runner.py - run_qa line 513

**S13**
- aether-backend/providers/base.py - CompletionResult line 45, ModelProvider line 85
- aether-backend/providers/factory.py - get_provider line 29

**S14**
- aether-frontend/src/pages/Studio.tsx - Workspace line 238, generate line 354, request line 64, example line 377, reverify line 344

**S15**
- aether-backend/main.py - lifespan line 11
- aether-frontend/src/App.tsx - Content line 5

**S16**
- aether-frontend/src/components/PlatformerCanvas.tsx - PlatformerCanvas line 4
- aether-frontend/src/game/platformer/PlatformerScene.ts - PlatformerScene.init line 70, PlatformerScene.preload line 103, PlatformerScene.create line 116, PlatformerScene.damage line 691, PlatformerScene.update line 758, PlatformerScene.snapshot line 713

**S17**
- aether-frontend/src/components/RunnerCanvas.tsx - RunnerCanvas line 6
- aether-frontend/src/game/runner/world.ts - RunnerWorld line 6, RunnerWorld.tick line 21, RunnerWorld.step line 22

**S18**
- aether-frontend/src/components/AdventureCanvas.tsx - AdventureCanvas line 4
- aether-frontend/src/game/adventure/AdventureScene.ts - AdventureScene.create line 53, AdventureScene.update line 297, AdventureScene.takeDamage line 211

**S19**
- aether-frontend/vite.config.ts - whole file

**S20**
- aether-backend/services/job_store.py - init_job_store line 35, create_job line 64, update_job line 118, mark_interrupted_jobs_on_startup line 171

**S21**
- aether-backend/services/capabilities.py - extract_requirements line 39, requirement_evidence line 55

**S22**
- aether-backend/services/adventure_assets.py - choose_art line 45, validate_catalog line 17, redistribution_manifest line 89
- aether-frontend/public/assets/registry.json - whole file

**S23**
- aether-frontend/src/game/adventure/art.ts - registerAnimations line 9, applyAsset line 16, terrainFrames line 40
- aether-backend/schemas/assets.py - AdventureArt line 44

**S24**
- aether-backend/services/event_store.py - init_event_store line 15, add_event line 35, get_events line 75

**S25**
- aether-backend/database.py - InMemoryDatabase line 108, get_db line 123

**S26**
- aether-frontend/src/game/adventure/behaviors.ts - BehaviorWorld line 9, BehaviorWorld.advance line 25, spawnPositions line 57

**S27**
- aether-frontend/src/game/platformer/gameplay.ts - Gameplay line 7, triggerReady line 37, platformPosition line 48, enemyStep line 56, bossStep line 90
- aether-frontend/src/game/platformer/behaviors.ts - iciclePhase line 11, resolveLevel line 4

**S28**
- aether-backend/services/boss.py - construct_arena line 5

**S29**
- aether-frontend/src/game/adventure/state.ts - AdventureState line 4, AdventureState.settle line 28, AdventureState.interact line 49, AdventureState.leave line 77

**S30**
- aether-frontend/src/game/adventure/regions.ts - biomeAt line 3

**S31**
- aether-backend/schemas/gameplay.py - AttackSequence line 11, EnemyArchetype line 24, SpawnRule line 39, Gameplay line 47

**S32**
- aether-frontend/src/game/runner/challenges.ts - jumpEnvelope line 3, reachableGate line 13, ChallengeStream line 37

**S33**
- aether-frontend/src/game/runner/presentation.ts - ArcadePainter line 13

**S34**
- aether-backend/services/orchestrator.py - run_single_job line 224, trigger_queue_processing line 97
- aether-backend/services/planner.py - plan_game line 214

**S35**
- aether-backend/services/repair.py - propose_repair line 197
- aether-backend/schemas/game_ir.py - GameIRPatch line 107, apply_patch line 123

**S36**
- aether-backend/providers/openai_compat.py - _inspect_429 line 53, OpenAICompatProvider.complete line 275, OpenAICompatProvider._trigger_fallback line 245

**S37**
- aether-backend/routes/auth.py - hash_password line 15, create_token line 18, register line 44, login line 78
- aether-backend/auth.py - get_current_user line 14
- aether-frontend/src/pages/Auth.tsx - Auth line 8

**S38**
- docs/eval/eval_openai_compat_gemini-3.5-flash-lite_20261016_091754.json - whole file
- docs/ITERATION10_RESULTS.md - whole file

**S39**
- aether-frontend/src/game/ArenaScene.ts - ArenaScene.create line 248, ArenaScene.handleAttack line 646, ArenaScene.update line 1162, ArenaScene.restartGame line 969
- aether-frontend/src/components/GameCanvas.tsx - whole file


### Official framework reading

- Pydantic models and validation: https://docs.pydantic.dev/latest/concepts/models/
- FastAPI BackgroundTasks: https://fastapi.tiangolo.com/tutorial/background-tasks/
- Phaser Arcade Physics: https://docs.phaser.io/phaser/concepts/physics/arcade
- Playwright Python introduction: https://playwright.dev/python/docs/intro

These links explain framework concepts only. They do not establish AETHER's implementation completeness or experimental results.

## 29 A final rehearsal exercise

Without reading the guide, explain one prompt through each of these objects: request body, persisted UUID, semantic requirement, feasibility decision, typed design, seed, constructed entity/link/quest, runtime state change, browser check and final status. Then explain what would change if the provider failed, if the requirement were unsupported, and if the runtime check failed.

Have your partner interrupt at each boundary with "where is that implemented" and "what does that not prove". If both of you can answer those follow-ups from the source and artifacts, you will be defending the system's actual engineering rather than memorizing a marketing description.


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

### Backend application

**aether-backend/auth.py**

Legacy HTTPBearer dependency and local HS256 JWT verification. Not attached to the active v2 job routes.

**aether-backend/database.py**

In-memory Motor-like collections/cursors for legacy platform records. Not the SQLite generation store.

**aether-backend/main.py**

Application entry point. Registers seven API routers, local CORS and startup seeding/interrupted-job cleanup.

**aether-backend/models.py**

Legacy platform request/response models for games, users, stats and the original generator.

**aether-backend/providers/__init__.py**

Python package marker; exposes package structure rather than implementing a game mechanic.

**aether-backend/providers/base.py**

Provider protocol, completion envelope, typed error codes and process-level request counters.

**aether-backend/providers/factory.py**

Loads provider configuration, supports injected test provider and selects mock/openai_compat.

**aether-backend/providers/mock.py**

Explicit deterministic legacy planning/repair responder for offline development and tests.

**aether-backend/providers/openai_compat.py**

HTTP chat-completions transport, bounded status-specific retries, model fallback and response extraction.

**aether-backend/routes/__init__.py**

Python package marker; exposes package structure rather than implementing a game mechanic.

**aether-backend/routes/auth.py**

Prototype local registration/login, SHA-256 password hashing and 72-hour JWT issuance.

**aether-backend/routes/games.py**

Legacy personal library/public feed/save/rename/pin/publish/delete/stat routes using in-memory saved_games.

**aether-backend/routes/games_v1.py**

Older arena REST submission/status/spec/QA/events/health and allowlisted artifact download endpoints.

**aether-backend/routes/generate.py**

Original mock generation endpoint. Returns fixed blueprint after simulated delay; active Studio does not use it.

**aether-backend/routes/platformer.py**

Active v2 lifecycle despite its historical filename. Accepts jobs, dispatches families, persists artifacts, runs QA, performs route repair and re-verification.

**aether-backend/routes/social.py**

Legacy likes, comments, shares and liked-state endpoints with prototype counters.

**aether-backend/routes/users.py**

Legacy profile and aggregate saved-game stats endpoint.

**aether-backend/schemas/__init__.py**

Python package marker; exposes package structure rather than implementing a game mechanic.

**aether-backend/schemas/adventure.py**

Adventure area/biome/actor/dialogue/quest and concrete map models with resource/reference/progression constraints.

**aether-backend/schemas/api.py**

V1 arena HTTP request/status/QA/event/health contracts; not the current v2 Generate model.

**aether-backend/schemas/assets.py**

Resolved artwork data, dimensions/animation/body metadata and visual-family/license coherence checks.

**aether-backend/schemas/game_ir.py**

V1 arena domain types, legal bounds, numeric patch type and clamped patch application.

**aether-backend/schemas/gameplay.py**

Top-down health, timed attack, enemy archetype, spawning and outcome components with resource-budget validation.

**aether-backend/schemas/platformer.py**

Platformer design/section/interaction/goal/boss and concrete IR models with dependency/reference validation.

**aether-backend/schemas/runner.py**

Runner/flap design, difficulty defaults, physics constraints and schema 2.2 IR.

**aether-backend/seed_data.py**

Populates prototype users/games for legacy gallery demonstrations during startup.

**aether-backend/services/__init__.py**

Python package marker; exposes package structure rather than implementing a game mechanic.

**aether-backend/services/adventure.py**

Adventure live/fixture planning, exclusions/return-loop normalization, world construction delegation, flood-fill/resource replay and assets.

**aether-backend/services/adventure_assets.py**

Registered coherent art selection, catalog integrity validation and safe resource redistribution allowlist.

**aether-backend/services/adventure_pipeline.py**

V2 adventure lifecycle: planning, art selection, construction/fidelity/static validation, QA, evidence and final state.

**aether-backend/services/adventure_qa.py**

Chromium adventure movement/art/dialogue/quest/door/combat/transition/restart probes with controlled placement.

**aether-backend/services/adventure_world.py**

Seeded 48x32 spatial grammars, protected paths, sealed chambers, prerequisite placement, actors and decoration.

**aether-backend/services/boss.py**

Specialized dedicated one-boss arena constructor; replaces normal platformer traversal assembly.

**aether-backend/services/boss_qa.py**

Dedicated boss browser probes using disclosed clock/position/final-HP control plus real projectiles and collisions.

**aether-backend/services/capabilities.py**

Bounded platformer phrase extraction and construction/runtime witnesses, distinct from semantic Intent.

**aether-backend/services/composition_qa.py**

Browser checks for top-down spawn safety, real timed sequences, roles, feedback, damage, score and restart.

**aether-backend/services/design_repair.py**

Local bounded section/gate dependency repair and stable same-area quest prerequisite ordering.

**aether-backend/services/design_validation.py**

JSON decode and one-correction planning boundary, preserving invalid candidates and diagnostic fields.

**aether-backend/services/event_store.py**

Append-only-by-service SQLite lifecycle events, optional rationale/diff and retrieval by event ID.

**aether-backend/services/game_factory.py**

Fixture keyword family routing and typed dispatch when parsing a saved concrete IR.

**aether-backend/services/game_registry.py**

Built-in v1 demo specifications and their resolution. Not a generated cloud game catalog.

**aether-backend/services/gameplay.py**

Explicit platformer mechanic guards, goal compilation, entity IDs, shared switch/door links and timer/supply validation.

**aether-backend/services/gameplay_qa.py**

Focused browser checks for platformer goals, interaction links, combat, world effects and campaign transitions.

**aether-backend/services/job_store.py**

SQLite generation row CRUD, serialized metadata, queue queries and interrupted-job startup handling.

**aether-backend/services/orchestrator.py**

V1 arena queue/worker state machine, trace/artifact writing, QA subprocess and two-round numeric repair lifecycle. V2 reuses artifact-root resolution.

**aether-backend/services/planner.py**

V1 arena system prompt derived from schema, local validation, bounded correction and result/provenance structure.

**aether-backend/services/platformer.py**

Live/fixture platformer design, explicit phrase guards, seeded geometry, campaign expansion and ballistic/static validation.

**aether-backend/services/platformer_qa.py**

Chromium platformer tests, controlled route launches, mechanic probes and delegation to component QA.

**aether-backend/services/qa_runner.py**

V1 arena Playwright check suite and explicitly patchable versus non-patchable failures.

**aether-backend/services/repair.py**

V1 model-proposed allowlisted numeric repair, rejected unknown/no-op/invalid patches and recorded diff.

**aether-backend/services/runner.py**

Runner live/fixture planning, semantic tuning bindings, IR assembly and v2 QA/finalization.

**aether-backend/services/runner_qa.py**

Runner real input/focus checks plus controlled collision/scoring and accelerated bounded-stream probes.

**aether-backend/services/semantic_intent.py**

Active semantic interpretation, source grounding, capability/control feasibility and requirement-to-IR/runtime fidelity.

**aether-backend/services/validator.py**

V1 arena Pydantic validation plus objective supply/attack compatibility and code-like/URL text guards.


### Frontend application and configuration

**aether-frontend/eslint.config.js**

Frontend source lint configuration and dist exclusion.

**aether-frontend/postcss.config.js**

PostCSS processing configuration for existing CSS stack.

**aether-frontend/src/App.css**

Existing application stylesheet; follow imports to determine active use rather than assuming all rules drive Studio.

**aether-frontend/src/App.tsx**

BrowserRouter and lazy dispatch: root/forge/studio use Studio, remaining routes load LegacyApp.

**aether-frontend/src/LegacyApp.tsx**

Older dark UI layout, sidebar/profile and Auth/Nexus/Vault/PlayGame routes; its Forge route is intercepted by App.

**aether-frontend/src/components/AdventureCanvas.tsx**

Phaser AdventureScene wrapper, touch controls, React mobile status via adventure-ui events and cleanup.

**aether-frontend/src/components/CommentsModal.tsx**

Legacy comments fetch/post/delete interface using platform game IDs.

**aether-frontend/src/components/GameCanvas.tsx**

Legacy Phaser ArenaScene mount and game lifecycle wrapper.

**aether-frontend/src/components/GlassPanel.tsx**

Reusable legacy visual container styling.

**aether-frontend/src/components/ManifestationCard.tsx**

Legacy saved-game card and social/play/publish-style actions.

**aether-frontend/src/components/PlatformerCanvas.tsx**

React lifecycle wrapper for Phaser PlatformerScene, scaling, input focus, touch controls and cleanup.

**aether-frontend/src/components/ProfileModal.tsx**

Legacy profile/account statistics modal.

**aether-frontend/src/components/RunnerCanvas.tsx**

Custom Canvas runner mount, animation frame loop, focus/input/restart, session best and window.__runner hook.

**aether-frontend/src/components/Sidebar.tsx**

Legacy navigation, library/history, context actions and auth/profile entry points.

**aether-frontend/src/components/SystemTerminal.tsx**

Legacy status/terminal presentation component; not the backend worker.

**aether-frontend/src/data/mockGames.ts**

Static demonstration gallery metadata; displayed genre labels are not engine support promises.

**aether-frontend/src/game/ArenaScene.ts**

Older v1 trusted arena runtime: seeded spawn/layout, enemy behaviors, attacks, objective win/loss, HUD and QA controls.

**aether-frontend/src/game/adventure/AdventureScene.ts**

Actual zero-gravity adventure/composed-survival Phaser scene, tile/actor/collision setup, dialogue, input, combat, scheduling and UI feedback.

**aether-frontend/src/game/adventure/art.ts**

Art preloading, authored directional animation registration, collision/origin alignment and terrain role-to-frame mapping.

**aether-frontend/src/game/adventure/behaviors.ts**

Seeded bounded BehaviorWorld spawn/attack scheduler and connected body-clearance spawn candidate generation.

**aether-frontend/src/game/adventure/regions.ts**

Returns the highest-priority containing biome by reverse region order.

**aether-frontend/src/game/adventure/state.ts**

Pure inventory, event sets, sequential quest/delivery/unlock/area state and restart initialization.

**aether-frontend/src/game/adventure/types.ts**

Frontend adventure/area/actor/quest/art/UI types and references to composed gameplay types.

**aether-frontend/src/game/feedback.ts**

Shared procedural impact/defeat/collect/activate/windup cues and counters.

**aether-frontend/src/game/gameir.ts**

Frontend v1 arena TypeScript types; some string unions are wider than backend enums.

**aether-frontend/src/game/platformer/PlatformerScene.ts**

Actual platformer/boss runtime: loading, world/physics, movement, interactions, AI, damage, HUD, transitions, restart and test hooks.

**aether-frontend/src/game/platformer/behaviors.ts**

Pure level-setting merge, icicle-state, basic enemy, exit-animation and transition decisions.

**aether-frontend/src/game/platformer/gameplay.ts**

Pure progress/link/objective engine, trigger sensors, bounded platform motion, enemy FSM and boss FSM.

**aether-frontend/src/game/platformer/types.ts**

Frontend platformer design/runtime/job response interfaces; compile-time shapes, not runtime JSON validation.

**aether-frontend/src/game/qaHook.ts**

Legacy QA hook/state TypeScript definitions, including mutable controlled test operations.

**aether-frontend/src/game/runner/challenges.ts**

Seeded motif stream, ballistic ground bounds, low/high-speed flap beam search and bounded local construction correction.

**aether-frontend/src/game/runner/presentation.ts**

ArcadePainter themes, atlas/scene roles, parallax, player poses, obstacles and visual feedback.

**aether-frontend/src/game/runner/world.ts**

Runner state and 120 Hz simulation, seeded RNG, jump/flap, scoring, collision, cleanup and restart.

**aether-frontend/src/game/savedDemos.ts**

Bundled saved arena demo specs, QA/events and metadata for explicitly offline replay.

**aether-frontend/src/index.css**

Global base/legacy typography and theme styles imported at browser startup.

**aether-frontend/src/lib/api.ts**

Legacy local auth, public/library/profile/social HTTP helpers and response types.

**aether-frontend/src/lib/apiClient.ts**

Legacy v1 game create/status/spec/QA/events HTTP client and explicit mock switch. Active Studio has its own request helper.

**aether-frontend/src/lib/mockApi.ts**

Frontend-only fake v1 lifecycle and sample response contracts for isolated UI development.

**aether-frontend/src/lib/supabase.ts**

Supabase client configuration scaffold. Current Auth.tsx does not call it for sign-in.

**aether-frontend/src/lib/utils.ts**

Small CSS class merging utility.

**aether-frontend/src/main.tsx**

Browser entry point. Imports global CSS and mounts App under React StrictMode.

**aether-frontend/src/pages/Auth.tsx**

Legacy local login/register form that calls lib/api.ts and updates the auth store.

**aether-frontend/src/pages/Forge.tsx**

Legacy v1 generation laboratory, polling/events/QA/trace, saved demos and fallback presentation.

**aether-frontend/src/pages/Nexus.tsx**

Legacy public saved-game gallery/social presentation; not automatic v2 job publication.

**aether-frontend/src/pages/PlayGame.tsx**

Legacy arena play route, sample/fallback/spec loading, GameCanvas, HUD and restart UI.

**aether-frontend/src/pages/Studio.tsx**

Active landing/workspace/play route. Prompt state, live/fixture submission, polling, samples, family canvas selection, design view and Inspector/export.

**aether-frontend/src/pages/Vault.tsx**

Legacy user profile/library/dashboard actions and statistics.

**aether-frontend/src/pages/studio.css**

Active Studio/landing layout, theme, responsive behavior, preview expansion and Inspector styling.

**aether-frontend/src/store/sidebarStore.ts**

Legacy sidebar open/history/profile UI state.

**aether-frontend/src/store/store.ts**

Legacy Zustand in-memory user/token store and logout.

**aether-frontend/tailwind.config.js**

Legacy Tailwind content/theme utilities configuration.

**aether-frontend/vite.config.ts**

React Vite plugin, loopback dev host and /api proxy to the configured backend.


### Tests

**aether-backend/tests/__init__.py**

Python package marker; exposes package structure rather than implementing a game mechanic.

**aether-backend/tests/test_adventure.py**

Regression tests for adventure. Named test definitions in the companion atlas identify the cases.

**aether-backend/tests/test_adventure_assets.py**

Regression tests for adventure assets. Named test definitions in the companion atlas identify the cases.

**aether-backend/tests/test_bench_runner.py**

Tests for AETHER Benchmark Tooling and Runner. Verifies metrics calculation, artifact generation, and banner behaviors with fake providers.

**aether-backend/tests/test_campaign.py**

Iteration 3 contracts and deterministic progression; no provider calls.

**aether-backend/tests/test_eval.py**

Unit tests for the Phase 5 evaluation harness (scripts/run_eval.py). Tests budget stopping, quota 429 stopping with partial results, not-run vs failed accounting, and mock banner behavior.

**aether-backend/tests/test_game_ir.py**

Unit and contract tests for GameIR v1.0 and Validator service. Validates frontend sample JSON specifications and negative boundary conditions.

**aether-backend/tests/test_gameplay_systems.py**

Focused composition, safety and campaign tests. No live provider requests.

**aether-backend/tests/test_iteration10.py**

Captured production failures and general dependency/fidelity regressions.

**aether-backend/tests/test_iteration6.py**

Acceptance cases and geometry invariants across seeds, without provider calls.

**aether-backend/tests/test_iteration7.py**

Regression tests for iteration7. Named test definitions in the companion atlas identify the cases.

**aether-backend/tests/test_iteration8.py**

Regression tests for iteration8. Named test definitions in the companion atlas identify the cases.

**aether-backend/tests/test_iteration9.py**

Focused semantic handoff, dependency and generation regressions.

**aether-backend/tests/test_jobs.py**

Tests for API v1 Endpoints, SQLite Job Store, and Event Store. Conforms to Phase 1 Acceptance Criteria.

**aether-backend/tests/test_mechanic_variety.py**

Unit tests for mechanic variety: - New EnemyType enum values: bouncer, patroller, dasher, shooter - ArenaLayout enum values: open, pillars, lanes, maze - ObjectiveType defeat_enemies rules: valid targets 1..30, rejected when attack_mode is avoid_only - VisualOverrides validation: label length limits, hex color validation, shape enums - MockModelProvider keyword routing: flappy/lanes, invaders/shooter, maze/pacman, bounce/pi...

**aether-backend/tests/test_openai_compat.py**

Unit and integration tests for OpenAICompatProvider quota handling and model request counting. Conforms to PART 1 requirements: - HTTP 429 quota-exhausted or daily limits: zero retries, immediate MODEL_HTTP_ERROR. - HTTP 429 with no retry hint: zero retries, immediate MODEL_HTTP_ERROR. - HTTP 429 per-minute rate limit: retried at most once after advised delay (capped at 65s). - Per-process model request counter tracks all m...

**aether-backend/tests/test_orchestrator.py**

Tests for Orchestrator State Machine and Worker Execution. Conforms to Phase 1 Acceptance Criteria.

**aether-backend/tests/test_planner.py**

Tests for the AETHER Game Planning Service and Model Providers. Conforms to Sections 5.1, 5.2, and 7.2 of the AETHER Specification.

**aether-backend/tests/test_platformer.py**

Regression tests for platformer. Named test definitions in the companion atlas identify the cases.

**aether-backend/tests/test_platformer_api.py**

API lifecycle unit tests use explicit browser stubs; real evidence lives in docs/evidence.

**aether-backend/tests/test_platformer_fidelity.py**

Regression tests for platformer fidelity. Named test definitions in the companion atlas identify the cases.

**aether-backend/tests/test_regional_dungeon.py**

Regression for the user's saved dark/garden dungeon and gated region placement.

**aether-backend/tests/test_repair.py**

Tests for the bounded parameter-repair service (services/repair.py) and the labeled mock repair responder. Conforms to Phase 4 acceptance criteria: patch validation, bounds, no-op rejection, extra=forbid.

**aether-backend/tests/test_slow_player.py**

Unit test for slow player wall-approach time scaling and repair trigger eligibility. Verifies that: 1. Dynamic wall approach step calculation provides enough time for schema min speed (100 px/s). 2. A QA report where movement_speed_consistent passes and only patchable survival checks fail correctly marks repair_recommended = True.

**aether-frontend/tests/adventure-state.test.mjs**

Regression tests for adventure-state.test. Named test definitions in the companion atlas identify the cases.

**aether-frontend/tests/iteration10.test.mjs**

Regression tests for iteration10.test. Named test definitions in the companion atlas identify the cases.

**aether-frontend/tests/iteration7.test.mjs**

Regression tests for iteration7.test. Named test definitions in the companion atlas identify the cases.

**aether-frontend/tests/iteration8.test.mjs**

Regression tests for iteration8.test. Named test definitions in the companion atlas identify the cases.

**aether-frontend/tests/iteration9.test.mjs**

Regression tests for iteration9.test. Named test definitions in the companion atlas identify the cases.

**aether-frontend/tests/platformer-behaviors.test.mjs**

Regression tests for platformer-behaviors.test. Named test definitions in the companion atlas identify the cases.


### Development and verification scripts

**aether-backend/scripts/api_walk.py**

Legacy v1 API acceptance walkthrough with deliberately fake QA/provider support for lifecycle testing, not real-play evidence.

**aether-backend/scripts/check_movement.py**

Movement and wall-sliding consistency probe/wrapper for the older arena runtime.

**aether-backend/scripts/e2e_smoke.py**

Legacy v1 server/submission/poll/spec/browser integration driver. Inspect provider mode and port ownership before execution.

**aether-backend/scripts/run_planner_bench.py**

Planner benchmark entry point; root version delegates to the backend implementation. Real-provider mode can consume requests.

**aether-backend/scripts/run_qa_all.py**

Browser QA across built-in legacy arena demo routes.

**aether-backend/scripts/run_qa_fixtures.py**

Intentionally broken legacy runtime fixtures that should fail selected QA checks.

**aether-backend/scripts/try_planner.py**

Planner command-line probe; root version delegates to backend implementation. Inspect provider before running.

**aether-backend/scripts/ui_smoke.py**

Older UI smoke-test entry point; root version delegates to backend driver. Selectors may reflect its original UI generation.

**scripts/aggregate_eval_results.py**

Aggregates saved legacy evaluation JSON into a chronological report. Does not establish current multi-genre success.

**scripts/api_walk.py**

Legacy v1 API acceptance walkthrough with deliberately fake QA/provider support for lifecycle testing, not real-play evidence.

**scripts/build_adventure_catalog.py**

Curates registered source artwork into terrain/animation/role metadata and validates resources; downloaded demo code is not the runtime.

**scripts/capture_theme_screenshots.py**

Captures older arena theme demo screenshots and a visual contact sheet.

**scripts/check_iteration10.py**

Replays captured production decisions through real family browser adapters without new provider inference.

**scripts/check_iteration2_generation_flow.py**

Creator submission and configured timer regression driver. Does not substitute client-side progress for backend events.

**scripts/check_iteration5_ui.py**

Creator integration probe using an explicit offline submission.

**scripts/check_iteration7.py**

Focused multi-family browser acceptance using saved/fixture inputs rather than new model inference.

**scripts/check_iteration7_api.py**

Persisted API integration driver with fixture/live options. Live work includes current semantic and design boundaries.

**scripts/check_iteration7_creator.py**

Creator submission, Inspector, controls and mobile tap probes in explicit offline mode.

**scripts/check_iteration8.py**

Fixture-backed runner Chromium and real-key control checks, separate from controlled-state functional probes.

**scripts/check_iteration9.py**

Focused typed gameplay composition acceptance driver and runtime evidence collection.

**scripts/check_movement.py**

Movement and wall-sliding consistency probe/wrapper for the older arena runtime.

**scripts/check_studio_ui.py**

Active creator UI checks; can inspect a saved job, restart and JSON artifact export.

**scripts/demo_check.py**

Checks provider configuration, backend/frontend and saved fallbacks. Optional ping can issue a real provider request.

**scripts/e2e_smoke.py**

Legacy v1 server/submission/poll/spec/browser integration driver. Inspect provider mode and port ownership before execution.

**scripts/evaluate_iteration2.py**

Historical persisted-API acceptance evaluation for selected prompts. Inspect mode and current interpretation/designer call count.

**scripts/evaluate_platformers.py**

Submits persisted platformer evaluations, keeping fixture/live modes and verification distinct. Live mode consumes provider requests.

**scripts/live_iteration10.py**

Runs current live cases under a shared budget or replays captured decisions with --replay; provenance categories must stay distinct.

**scripts/live_iteration9.py**

Explicit live semantic/designer verification of selected cases with bounded corrections. Consumes provider requests.

**scripts/make_fallback.py**

Packages selected saved arena evaluation specs/reports/events into public offline demo resources.

**scripts/platformer_fixtures.py**

Rebuilds explicit deterministic platformer fixture JSON. This changes sample files rather than calling a model.

**scripts/play_iteration10.py**

Real-time survival and runner trajectory checks. Adventure evasion uses disclosed teleports; runner trajectories use real keyboard controls.

**scripts/prepare_iteration8.py**

Creates deterministic runner acceptance configurations for local verification.

**scripts/rebuild_adventure_job.py**

Reconstructs a saved adventure design with current builder code, preserving provenance rather than asking the model again.

**scripts/rebuild_iteration2.py**

Developer rebuild of saved platformer designs and evidence; not an automatic repair agent result.

**scripts/rebuild_iteration5.py**

Developer rebuild of saved adventure designs using the configured local database/artifact root.

**scripts/rebuild_iteration6.py**

Developer rebuild of saved adventure designs followed by explicit browser retests.

**scripts/repair_demo.py**

Legacy numeric-repair demonstration with selectable offline/real-provider behavior and recorded diffs.

**scripts/replay_iteration9_api.py**

Injects captured model decisions into the actual persisted API/browser lifecycle, with no fresh provider inference.

**scripts/resume_iteration10.py**

Recovers saved interpretation/design decisions after a developer fix and may use a fresh design completion.

**scripts/retest_iteration7_live.py**

Re-verifies a previously saved live design after explicit developer normalization; not a clean fresh generation.

**scripts/run_eval.py**

Older arena full-pipeline benchmark runner, budget accounting, QA/evaluation records and result export.

**scripts/run_planner_bench.py**

Planner benchmark entry point; root version delegates to the backend implementation. Real-provider mode can consume requests.

**scripts/run_qa_all.py**

Browser QA across built-in legacy arena demo routes.

**scripts/run_qa_fixtures.py**

Intentionally broken legacy runtime fixtures that should fail selected QA checks.

**scripts/run_real_eval.ps1**

PowerShell entry point for configured real-model arena evaluation; this can consume provider requests.

**scripts/run_variety_qa.py**

Runs browser probes over older arena enemy/layout variety demos and can produce a contact sheet.

**scripts/start_all.ps1**

Local launcher for backend/frontend, provider health check and Studio browser. -Mock opens explicit fixture mode.

**scripts/stop_all.ps1**

Local server teardown utility. Review selected ports/processes before use on a shared machine.

**scripts/trace_iteration2.py**

Records actual parser/planner/construction contracts for diagnosis, with explicit provider provenance.

**scripts/try_planner.py**

Planner command-line probe; root version delegates to backend implementation. Inspect provider before running.

**scripts/ui_smoke.py**

Older UI smoke-test entry point; root version delegates to backend driver. Selectors may reflect its original UI generation.

**scripts/upgrade_adventure_art.py**

Developer-applied art upgrade for saved adventure jobs while preserving original design/geometry evidence; requires runtime re-verification.

**scripts/verify_iteration3.py**

Platformer/campaign runtime acceptance driver; optional live mode consumes provider work, fixture probes use controlled positions.

**scripts/verify_iteration4.py**

Focused mechanic/campaign acceptance with deterministic and optional live cases.

**scripts/verify_iteration5.py**

Adventure acceptance submissions through the API with fixture/live selection. Older call-count comments can predate semantic interpretation.

**scripts/verify_iteration6.py**

Adventure world/runtime acceptance, with explicit deterministic and optional live paths.

**scripts/verify_iteration9_examples.py**

Runs representative offline examples through the existing genre-specific browser QA adapters.

**scripts/verify_pipeline_e2e.py**

Historical Forge UI end-to-end repair driver. Its selectors and /forge assumptions need checking against the active Studio interception.

**scripts/verify_slow_player_qa.py**

Legacy arena regression for minimum-speed wall reach and whether failure classification permits numeric repair.


### Unused Next starter

**aether-web/eslint.config.mjs**

Unused starter lint configuration.

**aether-web/next.config.ts**

Unused starter Next configuration.

**aether-web/postcss.config.mjs**

Unused starter CSS pipeline configuration.

**aether-web/src/app/globals.css**

Unused starter global styling.

**aether-web/src/app/layout.tsx**

Unused Next.js starter root layout and metadata.

**aether-web/src/app/page.tsx**

Unused Next.js starter home page, separate from the active Vite product.

