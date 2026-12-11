# AETHER Code Atlas

Source snapshot audited 22 October 2026

Use this reference alongside AETHER_Defense_Guide.pdf. Paths are relative to the repository root C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main. Clickable absolute links below open the local source at the indexed line. Line locations can change after edits. No credential values are included.

The atlas inventories maintained application and utility code. Third-party dependency sources, generated bundles, bytecode, environment internals and historical copies are not personal implementation effort. A named definition index is not a line-by-line semantic proof; use the main guide to understand the algorithms and the indexed source to inspect every statement.

## Backend application

### aether-backend/auth.py

Legacy HTTPBearer dependency and local HS256 JWT verification. Not attached to the active v2 job routes.

Source size: 35 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [get_current_user](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/auth.py:14) - FunctionDef; lines 14 to 35.

### aether-backend/database.py

In-memory Motor-like collections/cursors for legacy platform records. Not the SQLite generation store.

Source size: 124 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [InMemoryCursor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:10) - ClassDef; lines 10 to 29. Mimics Motor's async cursor with sort and to_list.
- [InMemoryCursor.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:12) - FunctionDef; lines 12 to 15.
- [InMemoryCursor.sort](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:17) - FunctionDef; lines 17 to 20.
- [InMemoryCursor.to_list](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:22) - AsyncFunctionDef; lines 22 to 29.
- [InMemoryCollection](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:32) - ClassDef; lines 32 to 105. Mimics a Motor collection with basic CRUD operations.
- [InMemoryCollection.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:34) - FunctionDef; lines 34 to 37.
- [InMemoryCollection._matches](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:39) - FunctionDef; lines 39 to 58.
- [InMemoryCollection.find](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:60) - FunctionDef; lines 60 to 63.
- [InMemoryCollection.find_one](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:65) - AsyncFunctionDef; lines 65 to 69.
- [InMemoryCollection.insert_one](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:71) - AsyncFunctionDef; lines 71 to 72.
- [InMemoryCollection.insert_many](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:74) - AsyncFunctionDef; lines 74 to 76.
- [InMemoryCollection.update_one](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:78) - AsyncFunctionDef; lines 78 to 89.
- [InMemoryCollection.delete_one](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:91) - AsyncFunctionDef; lines 91 to 95.
- [InMemoryCollection.delete_many](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:97) - AsyncFunctionDef; lines 97 to 98.
- [InMemoryCollection.count_documents](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:100) - AsyncFunctionDef; lines 100 to 101.
- [InMemoryCollection.create_index](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:103) - AsyncFunctionDef; lines 103 to 105. No-op for in-memory â€” indexes aren't needed.
- [InMemoryDatabase](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:108) - ClassDef; lines 108 to 116. Mimics a Motor database with collection access.
- [InMemoryDatabase.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:110) - FunctionDef; lines 110 to 111.
- [InMemoryDatabase.__getitem__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:113) - FunctionDef; lines 113 to 116.
- [get_db](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/database.py:123) - FunctionDef; lines 123 to 124.

### aether-backend/main.py

Application entry point. Registers seven API routers, local CORS and startup seeding/interrupted-job cleanup.

Source size: 49 lines including whitespace/comments. This is not an authorship or effort metric.

HTTP routes declared here; full prefixes are registered in main.py:

- GET / at line 48

Named definitions and locations:

- [lifespan](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/main.py:11) - AsyncFunctionDef; lines 11 to 24.
- [root](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/main.py:48) - AsyncFunctionDef; lines 48 to 49.

### aether-backend/models.py

Legacy platform request/response models for games, users, stats and the original generator.

Source size: 66 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [User](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/models.py:5) - ClassDef; lines 5 to 12.
- [GameCreate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/models.py:14) - ClassDef; lines 14 to 17.
- [GameResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/models.py:19) - ClassDef; lines 19 to 35.
- [GameRename](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/models.py:37) - ClassDef; lines 37 to 38.
- [GameUpdate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/models.py:40) - ClassDef; lines 40 to 43.
- [UserStats](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/models.py:45) - ClassDef; lines 45 to 51.
- [UserProfileResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/models.py:53) - ClassDef; lines 53 to 59.
- [CommentCreate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/models.py:61) - ClassDef; lines 61 to 62.
- [GenerateRequest](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/models.py:64) - ClassDef; lines 64 to 66.

### aether-backend/providers/__init__.py

Python package marker; exposes package structure rather than implementing a game mechanic.

Source size: 31 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-backend/providers/base.py

Provider protocol, completion envelope, typed error codes and process-level request counters.

Source size: 91 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [get_model_request_count](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:16) - FunctionDef; lines 16 to 20. Returns the total number of model requests executed, or count for a specific model.
- [get_model_requests_by_model](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:23) - FunctionDef; lines 23 to 25. Returns a copy of request counts per model.
- [increment_model_request_count](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:28) - FunctionDef; lines 28 to 34. Increments and returns the process model request count (overall and per-model).
- [reset_model_request_count](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:37) - FunctionDef; lines 37 to 41. Resets the process model request count to zero (useful for tests).
- [CompletionResult](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:45) - ClassDef; lines 45 to 55.
- [CompletionResult.__post_init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:53) - FunctionDef; lines 53 to 55.
- [ProviderError](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:58) - ClassDef; lines 58 to 63. Base exception for model provider errors.
- [ProviderError.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:60) - FunctionDef; lines 60 to 63.
- [ModelTimeoutError](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:66) - ClassDef; lines 66 to 69. Raised when a model completion request times out (MODEL_TIMEOUT).
- [ModelTimeoutError.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:68) - FunctionDef; lines 68 to 69.
- [ModelHttpError](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:72) - ClassDef; lines 72 to 75. Raised when an HTTP error or communication failure occurs (MODEL_HTTP_ERROR).
- [ModelHttpError.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:74) - FunctionDef; lines 74 to 75.
- [ModelOutputInvalidError](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:78) - ClassDef; lines 78 to 81. Raised when model output is structurally corrupted or missing (MODEL_OUTPUT_INVALID).
- [ModelOutputInvalidError.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:80) - FunctionDef; lines 80 to 81.
- [ModelProvider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:85) - ClassDef; lines 85 to 91. Protocol interface defining the contract for all AETHER Model Providers.
- [ModelProvider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/base.py:87) - FunctionDef; lines 87 to 91. Executes a synchronous completion call against the underlying model backend.

### aether-backend/providers/factory.py

Loads provider configuration, supports injected test provider and selects mock/openai_compat.

Source size: 54 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [set_custom_provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/factory.py:23) - FunctionDef; lines 23 to 26. Sets a global custom provider override (used for testing and evaluation).
- [get_provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/factory.py:29) - FunctionDef; lines 29 to 53. Factory function returning the configured ModelProvider. Reads MODEL_PROVIDER environment variable: 'mock' | 'openai_compat'. Defaults to 'mock' if unspecified.

### aether-backend/providers/mock.py

Explicit deterministic legacy planning/repair responder for offline development and tests.

Source size: 370 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [MockModelProvider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/mock.py:33) - ClassDef; lines 33 to 370. Offline model provider that generates valid GameIR JSON specs based on sample game designs in aether-frontend/src/game, matching keywords like 'spooky', 'pirate', 'robot'/'sci-fi', 'cozy', and 'hard'.
- [MockModelProvider.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/mock.py:40) - FunctionDef; lines 40 to 41.
- [MockModelProvider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/mock.py:43) - FunctionDef; lines 43 to 318.
- [MockModelProvider._complete_repair](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/mock.py:320) - FunctionDef; lines 320 to 370. MOCK REPAIR RESPONDER (deterministic rules, not a model; only active for MODEL_PROVIDER=mock). Makes the spec easier for the failed playability checks: enemy speed <= 45% of player speed, <= 6 enemies, >= 3 HP, difficulty <= 3. If the spec already satisfies those rules it tightens progressively (x0.75 speed, -1 enemy, +1 HP), so repeated repairs never return a no-op.

### aether-backend/providers/openai_compat.py

HTTP chat-completions transport, bounded status-specific retries, model fallback and response extraction.

Source size: 441 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [get_process_active_model](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:36) - FunctionDef; lines 36 to 38. Returns the currently active fallback model in this process, if any.
- [get_process_fallback_history](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:41) - FunctionDef; lines 41 to 43. Returns all fallback events recorded in this process.
- [reset_process_fallback_state](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:46) - FunctionDef; lines 46 to 50. Resets process-level active model and fallback history (for tests).
- [_inspect_429](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:53) - FunctionDef; lines 53 to 148. Evaluates an HTTP 429 response according to Part 1 specification: - If it indicates a daily or quota-exhausted limit, or gives no retry hint: returns (True, None) meaning "DO NOT RETRY, raise MODEL_HTTP_ERROR immediately". - If it is a per-minute rate limit with a retry hint: returns (False, advised_delay_seconds) where delay is positive (to be capped at 65.0s).
- [OpenAICompatProvider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:151) - ClassDef; lines 151 to 441. Adapter for any OpenAI-compatible chat completions endpoint (Gemini, Tokenra, Groq, local vLLM/Ollama, etc.). Uses httpx synchronous client with a configurable timeout. Fallback Chain: - Configured with MODEL_FALLBACKS (comma-separated model IDs). - On quota-type 429, or 503/timeout after one allowed retry, switches to the next model in the chain. - Switches persist for all subsequent requests in this process. - If all models are exhausted, raises MODEL_HTTP_ERROR. - Never hides a switch: returns model_used in CompletionResult, tracks per-model request counts. - Handles 200 with missing/emp...
- [OpenAICompatProvider.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:165) - FunctionDef; lines 165 to 235.
- [OpenAICompatProvider.get_recent_fallbacks](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:237) - FunctionDef; lines 237 to 239. Returns fallbacks that occurred during recent completions.
- [OpenAICompatProvider.clear_recent_fallbacks](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:241) - FunctionDef; lines 241 to 243. Clears recent fallbacks.
- [OpenAICompatProvider._trigger_fallback](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:245) - FunctionDef; lines 245 to 273. Switches to the next model in candidate_models if fallback is permitted. Returns True if switched, False if fallback is disabled or chain is exhausted.
- [OpenAICompatProvider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/providers/openai_compat.py:275) - FunctionDef; lines 275 to 441.

### aether-backend/routes/__init__.py

Python package marker; exposes package structure rather than implementing a game mechanic.

Source size: 1 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-backend/routes/auth.py

Prototype local registration/login, SHA-256 password hashing and 72-hour JWT issuance.

Source size: 101 lines including whitespace/comments. This is not an authorship or effort metric.

HTTP routes declared here; full prefixes are registered in main.py:

- POST /register at line 44
- POST /login at line 78

Named definitions and locations:

- [hash_password](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/auth.py:15) - FunctionDef; lines 15 to 16.
- [create_token](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/auth.py:18) - FunctionDef; lines 18 to 26.
- [RegisterRequest](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/auth.py:28) - ClassDef; lines 28 to 31.
- [LoginRequest](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/auth.py:33) - ClassDef; lines 33 to 35.
- [AuthResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/auth.py:37) - ClassDef; lines 37 to 41.
- [register](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/auth.py:44) - AsyncFunctionDef; lines 44 to 75.
- [login](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/auth.py:78) - AsyncFunctionDef; lines 78 to 101.

### aether-backend/routes/games.py

Legacy personal library/public feed/save/rename/pin/publish/delete/stat routes using in-memory saved_games.

Source size: 150 lines including whitespace/comments. This is not an authorship or effort metric.

HTTP routes declared here; full prefixes are registered in main.py:

- GET /library at line 12
- GET / at line 27
- POST /save at line 42
- PATCH /{game_id} at line 67
- DELETE /{game_id} at line 107
- PATCH /{game_id}/share at line 121
- GET /{game_id}/stats at line 138

Named definitions and locations:

- [get_library](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games.py:12) - AsyncFunctionDef; lines 12 to 24. Get all games for the authenticated user (sidebar history).
- [get_public_games](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games.py:27) - AsyncFunctionDef; lines 27 to 39. Get all publicly shared games (Nexus feed).
- [save_game](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games.py:42) - AsyncFunctionDef; lines 42 to 64. Save a new game to the user's library.
- [update_game](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games.py:67) - AsyncFunctionDef; lines 67 to 104. Update a game (rename, pin/unpin, publish). Used by sidebar context menu.
- [delete_game](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games.py:107) - AsyncFunctionDef; lines 107 to 118. Delete a game from the user's library.
- [share_game](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games.py:121) - AsyncFunctionDef; lines 121 to 135. Toggle a game's public visibility.
- [get_game_stats](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games.py:138) - AsyncFunctionDef; lines 138 to 150. Get stats for a single game.

### aether-backend/routes/games_v1.py

Older arena REST submission/status/spec/QA/events/health and allowlisted artifact download endpoints.

Source size: 279 lines including whitespace/comments. This is not an authorship or effort metric.

HTTP routes declared here; full prefixes are registered in main.py:

- GET /health at line 56
- POST /games at line 96
- GET /games/{game_id} at line 150
- GET /games/{game_id}/spec at line 183
- GET /games/{game_id}/qa at line 214
- GET /games/{game_id}/events at line 244
- GET /games/{game_id}/artifacts/{name} at line 261

Named definitions and locations:

- [_validate_uuid](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games_v1.py:44) - FunctionDef; lines 44 to 49.
- [get_health](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games_v1.py:56) - AsyncFunctionDef; lines 56 to 84. Returns system status, active provider, model ID, and boolean key status.
- [create_game](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games_v1.py:96) - AsyncFunctionDef; lines 96 to 139. Submits a natural language prompt, stores job, and queues generation.
- [get_game_status](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games_v1.py:150) - AsyncFunctionDef; lines 150 to 176. Retrieves current execution status, QA summary, and error information.
- [get_game_spec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games_v1.py:183) - AsyncFunctionDef; lines 183 to 207. Returns validated GameIR specification for a game.
- [get_game_qa_report](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games_v1.py:214) - AsyncFunctionDef; lines 214 to 233. Returns latest Playwright QA report for a game.
- [get_game_events](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games_v1.py:244) - AsyncFunctionDef; lines 244 to 254. Returns ordered lifecycle events for a game.
- [download_game_artifact](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/games_v1.py:261) - AsyncFunctionDef; lines 261 to 279. Safely serves whitelisted generation artifacts.

### aether-backend/routes/generate.py

Original mock generation endpoint. Returns fixed blueprint after simulated delay; active Studio does not use it.

Source size: 40 lines including whitespace/comments. This is not an authorship or effort metric.

HTTP routes declared here; full prefixes are registered in main.py:

- POST / at line 27

Named definitions and locations:

- [generate_game](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/generate.py:27) - AsyncFunctionDef; lines 27 to 40.

### aether-backend/routes/platformer.py

Active v2 lifecycle despite its historical filename. Accepts jobs, dispatches families, persists artifacts, runs QA, performs route repair and re-verification.

Source size: 290 lines including whitespace/comments. This is not an authorship or effort metric.

HTTP routes declared here; full prefixes are registered in main.py:

- POST /games at line 203
- GET /games/{gid} at line 214
- GET /games/{gid}/spec at line 229
- POST /games/{gid}/verify at line 279

Named definitions and locations:

- [browser_report](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/platformer.py:22) - FunctionDef; lines 22 to 28.
- [Generate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/platformer.py:31) - ClassDef; lines 31 to 34.
- [save](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/platformer.py:37) - FunctionDef; lines 37 to 40.
- [run](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/platformer.py:43) - AsyncFunctionDef; lines 43 to 199.
- [generate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/platformer.py:203) - AsyncFunctionDef; lines 203 to 210.
- [inspect](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/platformer.py:214) - AsyncFunctionDef; lines 214 to 225.
- [spec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/platformer.py:229) - AsyncFunctionDef; lines 229 to 233.
- [reverify_job](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/platformer.py:236) - AsyncFunctionDef; lines 236 to 275.
- [reverify](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/platformer.py:279) - AsyncFunctionDef; lines 279 to 290.

### aether-backend/routes/social.py

Legacy likes, comments, shares and liked-state endpoints with prototype counters.

Source size: 164 lines including whitespace/comments. This is not an authorship or effort metric.

HTTP routes declared here; full prefixes are registered in main.py:

- POST /{game_id}/like at line 34
- GET /{game_id}/comments at line 74
- POST /{game_id}/comments at line 87
- DELETE /{game_id}/comments/{comment_id} at line 122
- POST /{game_id}/share at line 142
- GET /{game_id}/liked at line 160

Named definitions and locations:

- [CommentOut](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:13) - ClassDef; lines 13 to 19.
- [CommentIn](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:21) - ClassDef; lines 21 to 22.
- [LikeResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:24) - ClassDef; lines 24 to 26.
- [ShareResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:28) - ClassDef; lines 28 to 29.
- [toggle_like](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:34) - AsyncFunctionDef; lines 34 to 69. Toggle like on a game. If already liked, unlike it.
- [get_comments](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:74) - AsyncFunctionDef; lines 74 to 84. Get all comments for a game.
- [add_comment](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:87) - AsyncFunctionDef; lines 87 to 119. Add a comment to a game.
- [delete_comment](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:122) - AsyncFunctionDef; lines 122 to 137. Delete your own comment.
- [share_game](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:142) - AsyncFunctionDef; lines 142 to 155. Increment share count (called when user copies share link).
- [check_liked](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/social.py:160) - AsyncFunctionDef; lines 160 to 164. Check if the current user has liked a game.

### aether-backend/routes/users.py

Legacy profile and aggregate saved-game stats endpoint.

Source size: 90 lines including whitespace/comments. This is not an authorship or effort metric.

HTTP routes declared here; full prefixes are registered in main.py:

- GET /me at line 10
- PATCH /me at line 74

Named definitions and locations:

- [get_profile](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/users.py:10) - AsyncFunctionDef; lines 10 to 71. Get the current user's profile with aggregated stats and deployed games.
- [update_profile](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/routes/users.py:74) - AsyncFunctionDef; lines 74 to 90. Update user profile (display_name, subscription).

### aether-backend/schemas/__init__.py

Python package marker; exposes package structure rather than implementing a game mechanic.

Source size: 1 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-backend/schemas/adventure.py

Adventure area/biome/actor/dialogue/quest and concrete map models with resource/reference/progression constraints.

Source size: 174 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Contract](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:8) - ClassDef; lines 8 to 9.
- [Dialogue](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:12) - ClassDef; lines 12 to 15.
- [BiomeRegion](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:18) - ClassDef; lines 18 to 30.
- [BiomeRegion.bounds](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:28) - FunctionDef; lines 28 to 30.
- [Actor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:33) - ClassDef; lines 33 to 44.
- [Goal](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:47) - ClassDef; lines 47 to 53.
- [AreaDesign](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:56) - ClassDef; lines 56 to 60.
- [AdventureDesign](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:63) - ClassDef; lines 63 to 130.
- [AdventureDesign.references](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:77) - FunctionDef; lines 77 to 130.
- [PlacedActor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:133) - ClassDef; lines 133 to 136.
- [AreaIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:139) - ClassDef; lines 139 to 148.
- [AdventureIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:151) - ClassDef; lines 151 to 174.
- [AdventureIR.design_contract](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/adventure.py:168) - FunctionDef; lines 168 to 174.

Dialogue fields and declared defaults

```python
greeting: list[str] = Field(default_factory=lambda: ['Welcome, traveler.'], min_length=1, max_length=4)
active: list[str] = Field(default_factory=lambda: ['Your journey is still ahead.'], min_length=1, max_length=4)
completed: list[str] = Field(default_factory=lambda: ['Thank you for your help!'], min_length=1, max_length=4)
```

BiomeRegion fields and declared defaults

```python
id: str = Field(pattern='^[a-z][a-z0-9_]{0,39}$')
name: str = Field(max_length=60)
biome: Literal['forest', 'garden', 'dark', 'snow', 'frozen_lake', 'icy_ruins']
x: int = Field(ge=1, le=44)
y: int = Field(ge=1, le=28)
width: int = Field(ge=3, le=46)
height: int = Field(ge=3, le=30)
slippery: bool = False
```

Actor fields and declared defaults

```python
region: str | None = None
id: str = Field(pattern='^[a-z][a-z0-9_]{0,39}$')
kind: Literal['npc', 'item', 'door', 'switch', 'enemy', 'landmark', 'treasure']
name: str = Field(min_length=1, max_length=60)
area: int = Field(default=0, ge=0, le=2)
role: str = Field(default='', max_length=80)
item: str = Field(default='', max_length=40)
quantity: int = Field(default=1, ge=1, le=10)
requires: list[str] = Field(default_factory=list, max_length=5)
behavior: Literal['patrol', 'chase'] = 'chase'
dialogue: Dialogue = Field(default_factory=Dialogue)
```

Goal fields and declared defaults

```python
kind: Literal['talk', 'collect', 'deliver', 'explore', 'defeat', 'activate', 'unlock']
target: str
count: int = Field(default=1, ge=1, le=10)
text: str = Field(min_length=1, max_length=140)
item: str = Field(default='', max_length=40)
delivery_items: dict[str, int] = Field(default_factory=dict, max_length=10)
```

AreaDesign fields and declared defaults

```python
layout: Literal['auto', 'open', 'chambers', 'cover', 'woodland'] = 'auto'
regions: list[BiomeRegion] = Field(default_factory=list, max_length=8)
name: str = Field(min_length=1, max_length=60)
environment: Literal['village', 'forest', 'ruins', 'dungeon', 'cave']
```

AdventureDesign fields and declared defaults

```python
genre: Literal['adventure'] = 'adventure'
title: str = Field(min_length=1, max_length=70)
premise: str = Field(max_length=500)
theme: Literal['woodland', 'dark', 'fantasy'] = 'woodland'
art_style: str = Field(default='auto', pattern='^[a-z_]{1,40}$')
areas: list[AreaDesign] = Field(min_length=1, max_length=3)
actors: list[Actor] = Field(default_factory=list, max_length=32)
quests: list[Goal] = Field(default_factory=list, max_length=16)
gameplay: Gameplay | None = None
combat: bool = False
unsupported: list[str] = Field(default_factory=list, max_length=20)
```

PlacedActor fields and declared defaults

```python
x: int
y: int
pickups: list[dict[str, int]] = Field(default_factory=list)
```

AreaIR fields and declared defaults

```python
width: int
height: int
tiles: list[list[int]]
spawn: dict[str, int]
exit: dict[str, int]
actors: list[PlacedActor]
zones: list[dict] = Field(default_factory=list)
trees: list[dict[str, int]] = Field(default_factory=list)
buildings: list[dict[str, int]] = Field(default_factory=list)
```

AdventureIR fields and declared defaults

```python
schema_version: Literal['2.1'] = '2.1'
genre: Literal['adventure'] = 'adventure'
title: str
premise: str
theme: str
seed: int
tile_size: Literal[32] = 32
combat: bool
gameplay: Gameplay | None = None
art: AdventureArt | None = None
areas: list[AreaIR]
quests: list[Goal]
unsupported: list[str] = Field(default_factory=list)
requirements: list[dict] = Field(default_factory=list)
```

### aether-backend/schemas/api.py

V1 arena HTTP request/status/QA/event/health contracts; not the current v2 Generate model.

Source size: 79 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [GameCreateRequest](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/api.py:10) - ClassDef; lines 10 to 15. Payload for submitting a prompt to generate a new game.
- [GameCreateResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/api.py:18) - ClassDef; lines 18 to 23. Response returned upon successfully queuing a generation job (HTTP 202).
- [QASummary](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/api.py:26) - ClassDef; lines 26 to 30. Aggregate summary of QA checks.
- [GameStatusResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/api.py:33) - ClassDef; lines 33 to 46. Detailed status and metadata for a generation job.
- [GameEvent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/api.py:49) - ClassDef; lines 49 to 59. Discrete lifecycle event emitted during job execution.
- [HealthResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/api.py:62) - ClassDef; lines 62 to 73. System health and active model provider status.
- [ErrorResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/api.py:76) - ClassDef; lines 76 to 79. Standard error response payload.

GameCreateRequest fields and declared defaults

```python
prompt: str = Field(..., description='Natural language game design prompt (1-1200 chars)')
```

GameCreateResponse fields and declared defaults

```python
game_id: str
status: str = 'QUEUED'
stage: str = 'QUEUED'
message: str = 'Job accepted and queued for processing'
```

QASummary fields and declared defaults

```python
passed: int = 0
failed: int = 0
critical_failed: List[str] = Field(default_factory=list)
```

GameStatusResponse fields and declared defaults

```python
game_id: str
prompt: str
status: str
stage: str
attempt: int = 1
max_attempts: int = 3
created_at: str
updated_at: str
game_url: Optional[str] = None
qa_summary: Optional[QASummary] = None
error_code: Optional[str] = None
limitations: List[str] = Field(default_factory=list)
```

GameEvent fields and declared defaults

```python
id: Optional[int] = None
game_id: str
ts: str
stage: str
result: str
detail: str
attempt: int = 1
rationale: Optional[str] = None
diff: Optional[Dict[str, Any]] = None
```

HealthResponse fields and declared defaults

```python
status: str
provider: str
model: str
has_api_key: bool
model_requests: Optional[int] = None
model_used: Optional[str] = None
fallback_events: Optional[List[str]] = None
model_requests_by_model: Optional[Dict[str, int]] = None
```

ErrorResponse fields and declared defaults

```python
detail: str
error_code: Optional[str] = None
```

### aether-backend/schemas/assets.py

Resolved artwork data, dimensions/animation/body metadata and visual-family/license coherence checks.

Source size: 71 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [TextureAsset](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/assets.py:5) - ClassDef; lines 5 to 21.
- [AssetVisual](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/assets.py:24) - ClassDef; lines 24 to 27.
- [TerrainArt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/assets.py:30) - ClassDef; lines 30 to 41.
- [AdventureArt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/assets.py:44) - ClassDef; lines 44 to 71.
- [AdventureArt.coherent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/assets.py:59) - FunctionDef; lines 59 to 71.

TextureAsset fields and declared defaults

```python
id: str
pack_id: str
style_family: str
category: str
url: str = Field(pattern='^/assets/adventure/[a-zA-Z0-9_./-]+$')
width: int = Field(gt=0)
height: int = Field(gt=0)
frame_width: int = Field(gt=0)
frame_height: int = Field(gt=0)
sha256: str = Field(pattern='^[0-9a-f]{64}$')
license: str
redistributable: bool
scale: float = Field(gt=0, le=4)
animations: dict[str, dict[str, list[int]]] = Field(default_factory=dict)
body: dict[str, int] | None = None
source_path: str
```

AssetVisual fields and declared defaults

```python
asset: str
frame: int = Field(default=0, ge=0)
open_frame: int | None = Field(default=None, ge=0)
```

TerrainArt fields and declared defaults

```python
texture: str
ground: list[int]
path: int
edges: dict[str, int]
solid: int
decoration: int
indoor_ground: int
wall: int
debris: int
indoor_details: list[int] = Field(default_factory=list)
buildings: list[list[int]]
```

AdventureArt fields and declared defaults

```python
pack_id: str
style_family: str
catalog_version: str
source: str
license: str
license_files: list[str]
selection_reason: str
player: str
actors: dict[str, str]
assets: dict[str, TextureAsset]
roles: dict[str, AssetVisual]
terrain: TerrainArt
```

### aether-backend/schemas/game_ir.py

V1 arena domain types, legal bounds, numeric patch type and clamped patch application.

Source size: 162 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [VisualOverrides](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:21) - ClassDef; lines 21 to 29.
- [PlayerConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:32) - ClassDef; lines 32 to 37.
- [EnemyConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:40) - ClassDef; lines 40 to 45.
- [CollectibleConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:48) - ClassDef; lines 48 to 52.
- [ObjectiveConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:55) - ClassDef; lines 55 to 78.
- [ObjectiveConfig.validate_bounds](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:62) - FunctionDef; lines 62 to 78.
- [ControlsConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:81) - ClassDef; lines 81 to 85.
- [GameIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:88) - ClassDef; lines 88 to 104.
- [GameIRPatch](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:107) - ClassDef; lines 107 to 120. Constrained patch schema for the self-repair loop (Section 5.3). Only allow-listed tunable fields are permitted. Arbitrary keys are rejected.
- [apply_patch](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/game_ir.py:123) - FunctionDef; lines 123 to 162. Applies an allow-listed GameIRPatch onto an existing GameIR specification. Clamps numeric values to their legal contract boundaries and revalidates.

VisualOverrides fields and declared defaults

```python
player_label: Optional[str] = Field(None, max_length=24, description='Custom HUD label for player (max 24 chars)')
enemy_label: Optional[str] = Field(None, max_length=24, description='Custom HUD label for enemy (max 24 chars)')
collectible_label: Optional[str] = Field(None, max_length=24, description='Custom HUD label for collectible (max 24 chars)')
player_shape: Optional[ShapeType] = Field(None, description='Geometric primitive shape for player')
enemy_shape: Optional[ShapeType] = Field(None, description='Geometric primitive shape for enemies')
accent_hex: Optional[str] = Field(None, pattern='^#[0-9a-fA-F]{6}$', description='Custom accent hex color code (#RRGGBB)')
```

PlayerConfig fields and declared defaults

```python
move_speed: float = Field(..., ge=100.0, le=300.0, description='Player speed clamped to [100, 300]')
max_health: int = Field(..., ge=1, le=10, description='Player health clamped to [1, 10]')
attack_mode: AttackMode
```

EnemyConfig fields and declared defaults

```python
type: EnemyType
count: int = Field(..., ge=1, le=50, description='Count of this enemy type')
speed: float = Field(..., ge=20.0, le=250.0, description='Speed in pixels per second')
```

CollectibleConfig fields and declared defaults

```python
type: CollectibleType
count: int = Field(..., ge=0, le=50, description='Quantity of collectible items')
```

ObjectiveConfig fields and declared defaults

```python
type: ObjectiveType
target: int = Field(..., ge=1, description='Numeric target for the objective')
```

ControlsConfig fields and declared defaults

```python
movement: str = Field(..., min_length=1, max_length=50)
attack: Optional[str] = Field(None, max_length=50)
```

GameIR fields and declared defaults

```python
schema_version: Literal['1.0'] = '1.0'
title: str = Field(..., min_length=1, max_length=50, description='Game title (1-50 chars)')
genre: GameGenre
premise: str = Field(..., min_length=1, max_length=240, description='Short summary/premise (max 240 chars)')
theme: GameTheme
arena_layout: ArenaLayout = Field(default='open', description='Arena layout geometry')
visual_overrides: Optional[VisualOverrides] = Field(default=None, description='Optional custom visual labels and shapes')
player: PlayerConfig
enemies: List[EnemyConfig] = Field(..., min_length=1, max_length=2, description='1 to 2 enemy types')
collectibles: List[CollectibleConfig] = Field(default_factory=list, min_length=0, max_length=2, description='0 to 2 collectible types')
objective: ObjectiveConfig
difficulty: int = Field(..., ge=1, le=5, description='Difficulty rating 1 to 5')
controls: ControlsConfig
seed: Optional[int] = Field(None, description='Deterministic seed for repeatability')
```

GameIRPatch fields and declared defaults

```python
player_move_speed: Optional[float] = None
player_max_health: Optional[int] = None
enemy_speed_multiplier: Optional[float] = None
enemy_count: Optional[int] = None
objective_target: Optional[int] = None
difficulty: Optional[int] = None
rationale: Optional[str] = None
```

### aether-backend/schemas/gameplay.py

Top-down health, timed attack, enemy archetype, spawning and outcome components with resource-budget validation.

Source size: 77 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Component](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/gameplay.py:7) - ClassDef; lines 7 to 8.
- [AttackSequence](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/gameplay.py:11) - ClassDef; lines 11 to 21.
- [AttackSequence.readable_warning](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/gameplay.py:19) - FunctionDef; lines 19 to 21.
- [EnemyArchetype](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/gameplay.py:24) - ClassDef; lines 24 to 36.
- [EnemyArchetype.compatible](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/gameplay.py:33) - FunctionDef; lines 33 to 36.
- [SpawnRule](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/gameplay.py:39) - ClassDef; lines 39 to 44.
- [Gameplay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/gameplay.py:47) - ClassDef; lines 47 to 77. Relations: spawn timerâ†’random archetype; attack counterâ†’despawn; healthâ†’loss.
- [Gameplay.dependencies](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/gameplay.py:60) - FunctionDef; lines 60 to 77.

AttackSequence fields and declared defaults

```python
interval_ms: int = Field(default=1000, ge=250, le=10000)
shots: int = Field(default=5, ge=1, le=50)
windup_ms: int = Field(default=350, ge=150, le=2000)
projectile_speed: int = Field(default=180, ge=60, le=500)
after: Literal['despawn', 'repeat'] = 'despawn'
```

EnemyArchetype fields and declared defaults

```python
id: str = Field(pattern='^[a-z][a-z0-9_]{0,39}$')
name: str = Field(min_length=1, max_length=60)
behavior: Literal['chase', 'shooter', 'patrol']
speed: int = Field(default=65, ge=0, le=200)
health: int = Field(default=2, ge=1, le=30)
attack: AttackSequence | None = None
```

SpawnRule fields and declared defaults

```python
id: str = Field(pattern='^[a-z][a-z0-9_]{0,39}$')
archetypes: list[str] = Field(min_length=1, max_length=8)
interval_ms: int = Field(default=1800, ge=500, le=15000)
max_alive: int = Field(default=16, ge=1, le=40)
safe_radius: int = Field(default=220, ge=128, le=400)
```

Gameplay fields and declared defaults

```python
feedback: Literal['subtle', 'clear'] = 'clear'
health: int = Field(default=5, ge=1, le=20)
invulnerability_ms: int = Field(default=1000, ge=250, le=2000)
player_attack: bool = False
outcome: Literal['quests', 'endless', 'survive'] = 'quests'
duration_seconds: int | None = Field(default=None, ge=5, le=600)
scoring: Literal['none', 'survival_time'] = 'none'
archetypes: list[EnemyArchetype] = Field(default_factory=list, max_length=8)
spawns: list[SpawnRule] = Field(default_factory=list, max_length=4)
```

### aether-backend/schemas/platformer.py

Platformer design/section/interaction/goal/boss and concrete IR models with dependency/reference validation.

Source size: 303 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Contract](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:6) - ClassDef; lines 6 to 7.
- [BossEncounter](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:10) - ClassDef; lines 10 to 21.
- [BossEncounter.distinct_patterns](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:19) - FunctionDef; lines 19 to 21.
- [EnemyConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:24) - ClassDef; lines 24 to 28.
- [Motion](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:31) - ClassDef; lines 31 to 35.
- [GoalDesign](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:38) - ClassDef; lines 38 to 48.
- [GoalDesign.valid_selector](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:45) - FunctionDef; lines 45 to 48.
- [Goal](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:51) - ClassDef; lines 51 to 53.
- [InteractionDesign](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:56) - ClassDef; lines 56 to 62.
- [BehaviorLink](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:65) - ClassDef; lines 65 to 69.
- [Section](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:72) - ClassDef; lines 72 to 81.
- [RequestedFeature](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:84) - ClassDef; lines 84 to 91.
- [LevelDesign](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:94) - ClassDef; lines 94 to 116. A playable level; omitted settings inherit campaign defaults.
- [GameDesign](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:119) - ClassDef; lines 119 to 171.
- [GameDesign.consistent_levels](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:153) - FunctionDef; lines 153 to 171.
- [Platform](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:174) - ClassDef; lines 174 to 182.
- [Entity](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:185) - ClassDef; lines 185 to 198.
- [Player](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:201) - ClassDef; lines 201 to 206.
- [LevelIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:209) - ClassDef; lines 209 to 261.
- [LevelIR.gameplay_references](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:232) - FunctionDef; lines 232 to 261.
- [PlatformerIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:264) - ClassDef; lines 264 to 303.
- [PlatformerIR.campaign_references](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/platformer.py:289) - FunctionDef; lines 289 to 303.

BossEncounter fields and declared defaults

```python
name: str = Field(default='Knight Sentinel', max_length=60)
health: int = Field(default=12, ge=4, le=30)
telegraph_ms: int = Field(default=700, ge=500, le=1500)
cooldown_ms: int = Field(default=1700, ge=900, le=4000)
patterns: list[Literal['charge', 'volley', 'slam']] = Field(default_factory=lambda: ['charge', 'volley'], min_length=2, max_length=3)
victory: Literal['boss_defeat'] = 'boss_defeat'
ordinary_enemies: Literal[0] = 0
```

EnemyConfig fields and declared defaults

```python
health: int = Field(default=1, ge=1, le=3)
cooldown_ms: int = Field(default=1400, ge=400, le=5000)
telegraph_ms: int = Field(default=450, ge=150, le=1500)
radius: int = Field(default=300, ge=80, le=500)
```

Motion fields and declared defaults

```python
axis: Literal['horizontal', 'vertical'] = 'horizontal'
pattern: Literal['sine', 'ping_pong'] = 'sine'
distance: int = Field(default=54, ge=24, le=108)
period_ms: int = Field(default=3000, ge=2000, le=8000)
```

GoalDesign fields and declared defaults

```python
kind: Literal['defeat', 'activate', 'unlock', 'collect', 'survive', 'time_limit']
count: int = Field(default=0, ge=0, le=64, description='Zero means all available targets; explicit positive counts must be achievable')
seconds: int = Field(default=30, ge=1, le=180)
enemy_behavior: Literal['patrol', 'chase', 'shooter', 'turret', 'ambusher'] | None = None
```

Goal fields and declared defaults

```python
id: str = Field(min_length=1, max_length=80)
targets: list[str] = Field(default_factory=list, max_length=256)
```

InteractionDesign fields and declared defaults

```python
enable_platforms: bool = False
disable_hazards: bool = False
trigger: Literal['interact', 'touch', 'pressure', 'proximity', 'projectile'] = 'interact'
section: int = Field(default=0, ge=0, le=13)
door_section: int = Field(default=1, ge=0, le=13)
gate: str | None = Field(default=None, pattern='^[a-z][a-z0-9_]{0,39}$', description='Shared gate ID groups multiple switches into one all-sources door')
```

BehaviorLink fields and declared defaults

```python
sources: list[str] = Field(min_length=1, max_length=8)
target: str = Field(min_length=1, max_length=80)
condition: Literal['all', 'any'] = 'all'
action: Literal['open_door'] = 'open_door'
```

Section fields and declared defaults

```python
kind: Literal['meadow', 'ruins', 'factory', 'ascent', 'gauntlet', 'cavern', 'terraces', 'bridge']
length: int = Field(default=6, ge=4, le=10)
elevation: int = Field(default=0, ge=-1, le=2)
gap: int = Field(default=2, ge=1, le=3)
enemies: bool = True
hazards: bool = False
encounter: Literal['patrol', 'chase', 'shooter', 'turret', 'ambusher'] = 'patrol'
ai: EnemyConfig = Field(default_factory=EnemyConfig)
challenge: Literal['traversal', 'precision', 'combat', 'hazards', 'exploration', 'moving'] = 'traversal'
```

RequestedFeature fields and declared defaults

```python
source: str = Field(min_length=1, max_length=300)
capability: Literal['ice_environment', 'forest_environment', 'factory_environment', 'slippery', 'falling_icicles', 'exit_indicator', 'collectibles', 'patrol', 'robots', 'chase', 'ranged', 'moving_platforms', 'timed_hazards', 'checkpoints', 'multiple_levels', 'double_jump', 'dash', 'switches', 'pressure_plates', 'projectile_switches', 'combat_objective', 'timed_objective', 'survival_objective', 'turret', 'ambusher', 'player_projectiles', 'boss_duel', 'unsupported']
description: str = Field(min_length=1, max_length=300)
```

LevelDesign fields and declared defaults

```python
title: str = Field(min_length=1, max_length=80)
theme: Literal['forest', 'industrial', 'twilight', 'ice'] | None = None
topology: Literal['journey', 'ascent', 'terraces', 'cavern'] | None = None
difficulty: Literal['relaxed', 'balanced', 'challenging'] | None = None
objective: Literal['reach_exit', 'collect_and_exit'] | None = None
slippery: bool | None = None
falling_icicles: bool | None = None
timed_hazards: bool | None = None
moving_platforms: bool | None = None
platform_motion: Motion | None = None
player_attack: Literal['stomp', 'projectile'] | None = None
interactions: list[InteractionDesign] | None = Field(default=None, max_length=4)
objectives: list[GoalDesign] | None = Field(default=None, max_length=6)
checkpoints: bool | None = None
icicle_trigger: Literal['mixed', 'proximity', 'timer'] | None = None
hazard_period_ms: int | None = Field(default=None, ge=800, le=10000)
exit_style: Literal['shrine', 'gate', 'beacon'] | None = None
exit_indicator: Literal['none', 'glow', 'pulse', 'flash'] | None = None
collectible: Literal['crystals', 'relics'] | None = None
briefing: str = Field(default='', max_length=200)
sections: list[Section] = Field(min_length=5, max_length=14)
```

GameDesign fields and declared defaults

```python
boss: BossEncounter | None = None
collectibles_enabled: bool = True
title: str = Field(min_length=1, max_length=80)
premise: str = Field(min_length=1, max_length=500)
genre: Literal['platformer'] = 'platformer'
theme: Literal['forest', 'industrial', 'twilight', 'ice'] = 'forest'
difficulty: Literal['relaxed', 'balanced', 'challenging'] = 'balanced'
objective: Literal['reach_exit', 'collect_and_exit'] = 'collect_and_exit'
abilities: list[Literal['double_jump', 'dash']] = Field(default_factory=list, max_length=2)
checkpoints: bool = True
moving_platforms: bool = False
platform_motion: Motion = Field(default_factory=Motion)
player_attack: Literal['stomp', 'projectile'] = 'stomp'
interactions: list[InteractionDesign] = Field(default_factory=list, max_length=4)
objectives: list[GoalDesign] = Field(default_factory=list, max_length=6)
campaign_objectives: list[GoalDesign] = Field(default_factory=list, max_length=6)
slippery: bool = False
falling_icicles: bool = False
icicle_trigger: Literal['mixed', 'proximity', 'timer'] = 'mixed'
hazard_period_ms: int = Field(default=2200, ge=800, le=10000)
timed_hazards: bool = False
exit_indicator: Literal['none', 'glow', 'pulse', 'flash'] = 'none'
exit_style: Literal['shrine', 'gate', 'beacon'] = 'gate'
collectible: Literal['crystals', 'relics'] = 'crystals'
level_count: int = Field(default=1, ge=1, le=3)
levels: list[LevelDesign] = Field(default_factory=list, max_length=3)
topology: Literal['journey', 'ascent', 'terraces', 'cavern'] = 'journey'
sections: list[Section] = Field(min_length=5, max_length=14)
unsupported: list[str] = Field(default_factory=list, max_length=20)
design_notes: list[str] = Field(default_factory=list, max_length=20)
requested_features: list[RequestedFeature] = Field(default_factory=list, max_length=40)
```

Platform fields and declared defaults

```python
activation_sources: list[str] = Field(default_factory=list, max_length=4)
x: int
y: int
width: int = Field(ge=4, le=10)
kind: str
moving: bool = False
route: Literal['main', 'optional'] = 'main'
motion: Motion = Field(default_factory=Motion)
```

Entity fields and declared defaults

```python
disabled_by: list[str] = Field(default_factory=list, max_length=4)
boss: BossEncounter | None = None
id: str = Field(default='', max_length=80)
x: float
y: float
kind: Literal['crystal', 'enemy', 'spikes', 'checkpoint', 'exit', 'icicle', 'timed_hazard', 'switch', 'pressure_plate', 'door']
platform: int
behavior: Literal['patrol', 'chase', 'shooter', 'turret', 'ambusher'] = 'patrol'
ai: EnemyConfig = Field(default_factory=EnemyConfig)
activation: Literal['interact', 'touch', 'pressure', 'proximity', 'projectile'] = 'interact'
trigger: Literal['proximity', 'timer'] = 'proximity'
period_ms: int = Field(default=2200, ge=800, le=10000)
radius: int = Field(default=110, ge=40, le=400)
```

Player fields and declared defaults

```python
speed: float = 250
jump: float = 490
gravity: float = 1100
health: int = 3
abilities: list[str]
```

LevelIR fields and declared defaults

```python
boss: BossEncounter | None = None
title: str
width: int
height: int
spawn: dict[str, float]
objective: dict
platforms: list[Platform]
entities: list[Entity]
camera_mode: Literal['follow', 'vertical'] = 'follow'
theme: str | None = None
slippery: bool | None = None
exit_style: Literal['shrine', 'gate', 'beacon'] | None = None
exit_indicator: Literal['none', 'glow', 'pulse', 'flash'] | None = None
collectible: Literal['crystals', 'relics'] | None = None
difficulty: Literal['relaxed', 'balanced', 'challenging'] = 'balanced'
briefing: str = ''
topology: Literal['journey', 'ascent', 'terraces', 'cavern'] = 'journey'
goals: list[Goal] = Field(default_factory=list, max_length=10)
links: list[BehaviorLink] = Field(default_factory=list, max_length=4)
player_attack: Literal['stomp', 'projectile'] | None = None
```

PlatformerIR fields and declared defaults

```python
schema_version: Literal['2.0'] = '2.0'
genre: Literal['platformer'] = 'platformer'
title: str
theme: str
seed: int
tile_size: int = 36
width: int
height: int
spawn: dict[str, float]
player: Player
objective: dict
platforms: list[Platform]
entities: list[Entity]
slippery: bool = False
exit_indicator: Literal['none', 'glow', 'pulse', 'flash'] = 'none'
exit_style: Literal['shrine', 'gate', 'beacon'] = 'gate'
collectible: Literal['crystals', 'relics'] = 'crystals'
camera_mode: Literal['follow', 'vertical'] = 'follow'
levels: list[LevelIR] = Field(default_factory=list, max_length=3)
campaign_goals: list[Goal] = Field(default_factory=list, max_length=6)
requirements: list[dict] = Field(default_factory=list)
asset_pack: Literal['kenney_pixel_platformer'] = 'kenney_pixel_platformer'
```

### aether-backend/schemas/runner.py

Runner/flap design, difficulty defaults, physics constraints and schema 2.2 IR.

Source size: 84 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [ChallengeDesign](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/runner.py:5) - ClassDef; lines 5 to 14. Seconds are controller time, widths are a fraction of safe jump travel.
- [RunnerDesign](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/runner.py:23) - ClassDef; lines 23 to 79.
- [RunnerDesign.profile_defaults](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/runner.py:49) - FunctionDef; lines 49 to 64.
- [RunnerDesign.physics](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/runner.py:66) - FunctionDef; lines 66 to 79.
- [RunnerIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/schemas/runner.py:81) - ClassDef; lines 81 to 84.

ChallengeDesign fields and declared defaults

```python
patterns: list[Literal['single', 'rhythm', 'escalation', 'mixed', 'recovery', 'alternating', 'ascending', 'descending', 'corridor']] = Field(default_factory=lambda: ['single', 'rhythm', 'escalation', 'mixed', 'recovery'], min_length=1, max_length=9)
recovery: float = Field(default=0.4, ge=0.1, le=1.8)
spacing: float = Field(default=1.5, ge=0.8, le=2.8)
precision: float = Field(default=0.5, ge=0.2, le=0.85)
transition: float = Field(default=65, ge=10, le=170)
sequence_length: int = Field(default=4, ge=2, le=8)
rest_every: int = Field(default=4, ge=2, le=8)
```

RunnerDesign fields and declared defaults

```python
genre: Literal['runner'] = 'runner'
title: str = Field(default='Skyline Sprint', max_length=80)
mode: Literal['ground', 'flap'] = 'ground'
theme: Literal['neon', 'forest', 'factory', 'sky', 'ice'] = 'neon'
player: Literal['robot', 'creature', 'bird', 'cube'] = 'robot'
visual_style: Literal['pixel'] = 'pixel'
difficulty: Literal['easy', 'medium', 'hard', 'extreme'] = 'medium'
progression: Literal['stable', 'gradual', 'surge'] = 'gradual'
challenge: ChallengeDesign = Field(default_factory=ChallengeDesign)
exclusions: list[Literal['spike', 'gap', 'laser', 'barrier']] = Field(default_factory=list)
endless: bool = True
finish_distance: float = Field(default=3000, ge=500, le=50000)
speed: float = Field(default=280, ge=180, le=400)
max_speed: float = Field(default=370, ge=180, le=520)
acceleration: float = Field(default=1, ge=0, le=5)
gravity: float = Field(default=1500, ge=900, le=1800)
jump_impulse: float = Field(default=590, ge=520, le=650)
flap_impulse: float = Field(default=310, ge=260, le=360)
gap_height: float = Field(default=190, ge=96, le=260)
obstacles: list[Literal['spike', 'gap', 'laser', 'barrier']] = Field(default_factory=lambda: ['spike', 'gap', 'laser'], min_length=1)
scoring: Literal['distance', 'gaps'] = 'distance'
unsupported: list[str] = Field(default_factory=list)
```

RunnerIR fields and declared defaults

```python
schema_version: Literal['2.2'] = '2.2'
seed: int
requirements: list[dict] = Field(default_factory=list)
```

### aether-backend/seed_data.py

Populates prototype users/games for legacy gallery demonstrations during startup.

Source size: 206 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [seed_database](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/seed_data.py:120) - AsyncFunctionDef; lines 120 to 206. Seeds the in-memory DB with Ayaan's user and 9 games.

### aether-backend/services/__init__.py

Python package marker; exposes package structure rather than implementing a game mechanic.

Source size: 1 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-backend/services/adventure.py

Adventure live/fixture planning, exclusions/return-loop normalization, world construction delegation, flood-fill/resource replay and assets.

Source size: 332 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [is_adventure](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:12) - FunctionDef; lines 12 to 13.
- [fixture_design](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:16) - FunctionDef; lines 16 to 79.
- [fixture_design.actor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:24) - FunctionDef; lines 24 to 25.
- [fixture_design.quest](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:26) - FunctionDef; lines 26 to 27.
- [normalize_outdoor_return](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:83) - FunctionDef; lines 83 to 99. A delivery loop must stay on one traversable village/woodland map. Area portals are forward-only. Merge only an outdoor collection/return loop; never reorder objectives or silently merge dungeon gates/interiors.
- [plan](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:102) - FunctionDef; lines 102 to 184.
- [plan.prepare](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:157) - FunctionDef; lines 157 to 180.
- [enforce_requirements](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:187) - FunctionDef; lines 187 to 233. Small explicit corrections with preserved raw output; no extra provider request.
- [construct](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:236) - FunctionDef; lines 236 to 248.
- [validate_world](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:251) - FunctionDef; lines 251 to 311.
- [validate_world.reachable](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:271) - FunctionDef; lines 271 to 279.
- [asset_manifest](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:314) - FunctionDef; lines 314 to 317.
- [validate_assets](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure.py:320) - FunctionDef; lines 320 to 332.

### aether-backend/services/adventure_assets.py

Registered coherent art selection, catalog integrity validation and safe resource redistribution allowlist.

Source size: 102 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [catalog](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_assets.py:14) - FunctionDef; lines 14 to 14.
- [validate_catalog](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_assets.py:17) - FunctionDef; lines 17 to 42.
- [validate_catalog.check](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_assets.py:19) - FunctionDef; lines 19 to 19.
- [choose_art](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_assets.py:45) - FunctionDef; lines 45 to 86.
- [redistribution_manifest](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_assets.py:89) - FunctionDef; lines 89 to 102. Explicit allowlist for future game-resource exports; never export the raw archive.
- [redistribution_manifest.safe_file](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_assets.py:92) - FunctionDef; lines 92 to 96.

### aether-backend/services/adventure_pipeline.py

V2 adventure lifecycle: planning, art selection, construction/fidelity/static validation, QA, evidence and final state.

Source size: 76 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [run_adventure](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_pipeline.py:9) - AsyncFunctionDef; lines 9 to 76.

### aether-backend/services/adventure_qa.py

Chromium adventure movement/art/dialogue/quest/door/combat/transition/restart probes with controlled placement.

Source size: 167 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [run_browser_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_qa.py:7) - FunctionDef; lines 7 to 161.
- [run_browser_qa.record](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_qa.py:10) - FunctionDef; lines 10 to 12.

### aether-backend/services/adventure_world.py

Seeded 48x32 spatial grammars, protected paths, sealed chambers, prerequisite placement, actors and decoration.

Source size: 262 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [build_area](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_world.py:12) - FunctionDef; lines 12 to 262.
- [build_area.rect](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_world.py:20) - FunctionDef; lines 20 to 24.
- [build_area.path](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_world.py:27) - FunctionDef; lines 27 to 55.
- [build_area.chamber_allows](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_world.py:157) - FunctionDef; lines 157 to 160.
- [build_area.reserve](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/adventure_world.py:162) - FunctionDef; lines 162 to 175.

### aether-backend/services/boss.py

Specialized dedicated one-boss arena constructor; replaces normal platformer traversal assembly.

Source size: 18 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [construct_arena](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/boss.py:5) - FunctionDef; lines 5 to 18.

### aether-backend/services/boss_qa.py

Dedicated boss browser probes using disclosed clock/position/final-HP control plus real projectiles and collisions.

Source size: 53 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [run_browser_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/boss_qa.py:5) - FunctionDef; lines 5 to 52.
- [run_browser_qa.record](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/boss_qa.py:7) - FunctionDef; lines 7 to 7.

### aether-backend/services/capabilities.py

Bounded platformer phrase extraction and construction/runtime witnesses, distinct from semantic Intent.

Source size: 116 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [extract_requirements](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/capabilities.py:39) - FunctionDef; lines 39 to 52.
- [requirement_evidence](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/capabilities.py:55) - FunctionDef; lines 55 to 116.

### aether-backend/services/composition_qa.py

Browser checks for top-down spawn safety, real timed sequences, roles, feedback, damage, score and restart.

Source size: 107 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [run_browser_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/composition_qa.py:8) - FunctionDef; lines 8 to 96.
- [run_browser_qa.record](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/composition_qa.py:11) - FunctionDef; lines 11 to 11.
- [validate_world_from_spec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/composition_qa.py:99) - FunctionDef; lines 99 to 102.

### aether-backend/services/design_repair.py

Local bounded section/gate dependency repair and stable same-area quest prerequisite ordering.

Source size: 82 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [repair_dependencies](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/design_repair.py:9) - FunctionDef; lines 9 to 56.
- [repair_quest_order](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/design_repair.py:59) - FunctionDef; lines 59 to 82. Stable topological order within an area; revisiting remains valid there. Actors and resources are unchanged. Cross-area returns remain the existing world's responsibility; missing resources and cycles remain hard errors.

### aether-backend/services/design_validation.py

JSON decode and one-correction planning boundary, preserving invalid candidates and diagnostic fields.

Source size: 37 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [DesignFailure](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/design_validation.py:8) - ClassDef; lines 8 to 12.
- [DesignFailure.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/design_validation.py:10) - FunctionDef; lines 10 to 12.
- [decode](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/design_validation.py:15) - FunctionDef; lines 15 to 16.
- [validated_response](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/design_validation.py:19) - FunctionDef; lines 19 to 37.

### aether-backend/services/event_store.py

Append-only-by-service SQLite lifecycle events, optional rationale/diff and retrieval by event ID.

Source size: 93 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [init_event_store](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/event_store.py:15) - FunctionDef; lines 15 to 32. Initializes the events table in SQLite.
- [add_event](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/event_store.py:35) - FunctionDef; lines 35 to 72. Appends an immutable lifecycle event to the event store.
- [get_events](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/event_store.py:75) - FunctionDef; lines 75 to 93. Retrieves all events for a given game_id ordered chronologically.

### aether-backend/services/game_factory.py

Fixture keyword family routing and typed dispatch when parsing a saved concrete IR.

Source size: 16 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [genre_for_prompt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/game_factory.py:5) - FunctionDef; lines 5 to 8.
- [parse_ir](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/game_factory.py:11) - FunctionDef; lines 11 to 16.

### aether-backend/services/game_registry.py

Built-in v1 demo specifications and their resolution. Not a generated cloud game catalog.

Source size: 248 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [get_demo_spec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/game_registry.py:229) - FunctionDef; lines 229 to 232. Returns raw dictionary spec for a demo route key, if registered.
- [get_validated_demo_spec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/game_registry.py:238) - FunctionDef; lines 238 to 243. Returns a validated GameIR instance for a demo route key.
- [list_registered_demos](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/game_registry.py:246) - FunctionDef; lines 246 to 248. Returns list of registered demo route slugs.

### aether-backend/services/gameplay.py

Explicit platformer mechanic guards, goal compilation, entity IDs, shared switch/door links and timer/supply validation.

Source size: 131 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [compose_intent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay.py:9) - FunctionDef; lines 9 to 59. Explicit keyword guard; model-authored per-level selections remain authoritative.
- [compose_intent.requested](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay.py:13) - FunctionDef; lines 13 to 14.
- [compose_intent.add_goal](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay.py:17) - FunctionDef; lines 17 to 19.
- [compile_goals](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay.py:62) - FunctionDef; lines 62 to 70.
- [compile_interactions](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay.py:73) - FunctionDef; lines 73 to 109.
- [validate_gameplay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay.py:112) - FunctionDef; lines 112 to 131. Reference and supply checks complement, rather than replace, ballistic validation.

### aether-backend/services/gameplay_qa.py

Focused browser checks for platformer goals, interaction links, combat, world effects and campaign transitions.

Source size: 212 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [uses_components](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay_qa.py:8) - FunctionDef; lines 8 to 11.
- [verify_gameplay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay_qa.py:14) - FunctionDef; lines 14 to 212.
- [verify_gameplay.wait](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay_qa.py:16) - FunctionDef; lines 16 to 17.
- [verify_gameplay.teleport](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay_qa.py:18) - FunctionDef; lines 18 to 18.
- [verify_gameplay.press](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay_qa.py:19) - FunctionDef; lines 19 to 20.
- [verify_gameplay.restart](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay_qa.py:21) - FunctionDef; lines 21 to 25.
- [verify_gameplay.activate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay_qa.py:26) - FunctionDef; lines 26 to 34.
- [verify_gameplay.defeat](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/gameplay_qa.py:35) - FunctionDef; lines 35 to 47.

### aether-backend/services/job_store.py

SQLite generation row CRUD, serialized metadata, queue queries and interrupted-job startup handling.

Source size: 223 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [get_db_path](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:14) - FunctionDef; lines 14 to 23. Resolves the SQLite database path.
- [get_connection](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:26) - FunctionDef; lines 26 to 32. Creates a connection with row factory and busy timeout.
- [init_job_store](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:35) - FunctionDef; lines 35 to 61. Initializes the games table in SQLite.
- [create_job](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:64) - FunctionDef; lines 64 to 104. Persists a new job before processing begins.
- [get_job](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:107) - FunctionDef; lines 107 to 115. Retrieves a single job by its UUID string.
- [update_job](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:118) - FunctionDef; lines 118 to 145. Updates fields on an existing job and sets updated_at.
- [list_jobs](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:148) - FunctionDef; lines 148 to 155. Lists recent jobs ordered by created_at descending.
- [get_next_queued_job](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:158) - FunctionDef; lines 158 to 168. Gets the oldest QUEUED job for FIFO execution.
- [mark_interrupted_jobs_on_startup](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:171) - FunctionDef; lines 171 to 202. On system boot, marks all non-terminal jobs as FAILED (interrupted by restart). Terminal statuses: READY, READY_WITH_WARNINGS, FAILED.
- [_row_to_dict](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/job_store.py:205) - FunctionDef; lines 205 to 223. Converts a sqlite3.Row into a structured dictionary with JSON deserialization.

### aether-backend/services/orchestrator.py

V1 arena queue/worker state machine, trace/artifact writing, QA subprocess and two-round numeric repair lifecycle. V2 reuses artifact-root resolution.

Source size: 652 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [get_artifacts_dir](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:53) - FunctionDef; lines 53 to 61. Resolves the root directory for job artifacts.
- [get_friendly_error_message](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:64) - FunctionDef; lines 64 to 66. Returns a user-friendly explanation for an error code.
- [normalize_model_error_code](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:69) - FunctionDef; lines 69 to 76. Maps a provider/planner/repair error code to one of the documented job error codes.
- [append_trace](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:79) - FunctionDef; lines 79 to 94. Appends an event line to artifacts/<game_id>/agent_trace.jsonl.
- [trigger_queue_processing](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:97) - AsyncFunctionDef; lines 97 to 110. Triggers the FIFO queue worker. Concurrency limit 1: If a worker is already running, extra jobs wait in QUEUED.
- [QARunError](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:113) - ClassDef; lines 113 to 120. QA could not produce a report (timeout / crash). The job ends FAILED with QA_CRASHED.
- [QARunError.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:116) - FunctionDef; lines 116 to 120.
- [execute_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:123) - AsyncFunctionDef; lines 123 to 195. Runs one QA pass and returns the parsed report dict. QA_MODE=fake returns a canned PASS report (tests only; `real` is the default). Real mode runs `python -m services.qa_runner <url>?test=1` as a subprocess with a 180s timeout. Raises QARunError on timeout or when no JSON report can be parsed.
- [execute_qa.run_qa_subprocess](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:159) - FunctionDef; lines 159 to 170.
- [_fail_job](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:198) - FunctionDef; lines 198 to 221. Moves a job to the terminal FAILED state with a friendly message, event and trace line.
- [run_single_job](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/orchestrator.py:224) - AsyncFunctionDef; lines 224 to 652. Executes the full generation, QA and bounded-repair lifecycle for a single game job.

### aether-backend/services/planner.py

V1 arena system prompt derived from schema, local validation, bounded correction and result/provenance structure.

Source size: 365 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [PlanResult](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/planner.py:30) - ClassDef; lines 30 to 42. Result data structure returned by plan_game.
- [build_system_prompt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/planner.py:45) - FunctionDef; lines 45 to 159. Constructs the system prompt directly from the Pydantic schema enums and rules to guarantee zero drift between planner instructions and schemas/game_ir.py.
- [strip_code_fences](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/planner.py:162) - FunctionDef; lines 162 to 176. Removes markdown code fences surrounding or embedded within JSON output.
- [parse_and_validate_spec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/planner.py:179) - FunctionDef; lines 179 to 211. Parses LLM response text into GameIR spec and limitations. Returns (spec, validation_errors, limitations).
- [plan_game](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/planner.py:214) - FunctionDef; lines 214 to 365. Plans and validates a GameIR game specification from a natural language prompt. Rejects prompts that are empty or exceed 1200 characters (PROMPT_INVALID). Retries once on validation failure with error feedback. Never raises exceptions to the caller.

### aether-backend/services/platformer.py

Live/fixture platformer design, explicit phrase guards, seeded geometry, campaign expansion and ballistic/static validation.

Source size: 450 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [requested_level_count](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer.py:12) - FunctionDef; lines 12 to 16.
- [progression_specs](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer.py:19) - FunctionDef; lines 19 to 63. Deterministic compatibility planner for fixtures and older saved designs. Explicit model level specifications bypass this planner entirely.
- [fixture_design](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer.py:66) - FunctionDef; lines 66 to 100. Deterministic offline provider, never presented as language-model output.
- [plan](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer.py:103) - FunctionDef; lines 103 to 187.
- [plan.grounded](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer.py:165) - FunctionDef; lines 165 to 182.
- [construct](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer.py:191) - FunctionDef; lines 191 to 278.
- [validate_route](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer.py:281) - FunctionDef; lines 281 to 307.
- [enforce_explicit_requirements](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer.py:310) - FunctionDef; lines 310 to 441. Capability guard after model interpretation; modifications are inspectable, not silent.
- [validate_assets](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer.py:444) - FunctionDef; lines 444 to 450.

### aether-backend/services/platformer_qa.py

Chromium platformer tests, controlled route launches, mechanic probes and delegation to component QA.

Source size: 295 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [run_browser_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer_qa.py:7) - FunctionDef; lines 7 to 290.
- [run_browser_qa.record](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer_qa.py:10) - FunctionDef; lines 10 to 12.
- [run_browser_qa.finish_report](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/platformer_qa.py:13) - FunctionDef; lines 13 to 17.

### aether-backend/services/qa_runner.py

V1 arena Playwright check suite and explicitly patchable versus non-patchable failures.

Source size: 892 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [_measure_full_idle_window](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:42) - FunctionDef; lines 42 to 44. AETHER_QA_IDLE_FULL=1 observes the whole idle window (used to report real numbers).
- [_neutralize_enemies](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:47) - FunctionDef; lines 47 to 56. Pauses enemies (no movement, no damage) through the QA hook. The runtime checks (movement, attack, win/lose, restart...) must not be affected by how lethal the *spec* is; otherwise a too-hard spec would make a runtime check fail and be misclassified as a non-patchable bug.
- [_ensure_test_param](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:59) - FunctionDef; lines 59 to 64. Ensures ?test=1 is appended to activate window.__AETHER_GAME__.
- [_slugify_url](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:67) - FunctionDef; lines 67 to 71. Generates a filesystem-friendly name from a URL.
- [_get_game_time_seconds](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:74) - FunctionDef; lines 74 to 90. Returns elapsed game time in seconds from the hook, falling back to tick/60.
- [_reset_round](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:93) - FunctionDef; lines 93 to 122. Restarts the scene cleanly, preserves enemiesPaused, and ensures playing state.
- [_sample_motion](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:125) - FunctionDef; lines 125 to 176. Measures speed in continuous motion by waiting for velocity to establish, sampling start coordinate and gameTimeMs, waiting for min_game_duration of game time while keys remain held down, then sampling end coordinate. Returns (distance, elapsed_game_time_seconds, speed_px_per_sec).
- [run_movement_checks](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:179) - FunctionDef; lines 179 to 329. Measures straight speed, diagonal speed, and wall-sliding speeds along all 4 arena walls. Calculates speed as distance divided by elapsed game time from the hook, moving in a direction with free space. Asserts diagonal and wall-sliding speeds are within 15% of straight speed.
- [run_movement_checks.test_wall](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:229) - FunctionDef; lines 229 to 303. wall
- [_game_state](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:332) - FunctionDef; lines 332 to 333.
- [run_idle_survival_check](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:336) - FunctionDef; lines 336 to 390. Restarts the round cleanly, unpauses enemies, and gives NO keyboard input while enemies chase. The player must still be alive after `min_seconds`. Observation window is at most `max_wait` seconds (the loop exits early once the threshold is met unless `measure_full` is set).
- [_flee_vector](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:393) - FunctionDef; lines 393 to 430. Returns (vx, vy, nearest_distance): a unit steering direction chosen by a small look-ahead planner. For 16 candidate headings it predicts where the player would be after a short horizon (clamped inside the arena, so walls and corners are penalised automatically) and where every enemy would be if it chased that spot, then picks the heading that keeps the largest distance to the closest enemy. Ties lean toward the arena centre.
- [run_flee_bot_check](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:433) - FunctionDef; lines 433 to 510. A simple bot uses real keyboard input and the hook's getEnemyPositions()/getState().player to steer away from the nearest enemies (toward the arena centre near walls). It must stay alive for `required_seconds`.
- [run_flee_bot_check.apply_keys](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:450) - FunctionDef; lines 450 to 456.
- [run_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:513) - FunctionDef; lines 513 to 879. Launches headless Chromium using Playwright Sync API, runs 13 critical checks plus a screenshot check, and returns a structured QA report dict.
- [run_qa.record_check](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/qa_runner.py:529) - FunctionDef; lines 529 to 545.

### aether-backend/services/repair.py

V1 model-proposed allowlisted numeric repair, rejected unknown/no-op/invalid patches and recorded diff.

Source size: 268 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [RepairResult](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/repair.py:29) - ClassDef; lines 29 to 44. Outcome of one repair proposal.
- [RepairResult.ok](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/repair.py:43) - FunctionDef; lines 43 to 44.
- [build_repair_system_prompt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/repair.py:47) - FunctionDef; lines 47 to 82. System prompt for the repair agent. Allowed fields and ranges mirror schemas/game_ir.py.
- [build_repair_user_prompt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/repair.py:85) - FunctionDef; lines 85 to 137.
- [_flatten](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/repair.py:140) - FunctionDef; lines 140 to 148.
- [compute_spec_diff](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/repair.py:151) - FunctionDef; lines 151 to 163. Returns {"before": {path: old}, "after": {path: new}} containing only the changed leaf fields.
- [parse_patch](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/repair.py:166) - FunctionDef; lines 166 to 194. Parses and validates a model reply into a GameIRPatch (extra=forbid). Returns (patch, errors).
- [propose_repair](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/repair.py:197) - FunctionDef; lines 197 to 268. Asks `provider` for a parameter patch that fixes the failed checks in `qa_report`. Never raises: provider errors are returned as RepairResult(errors=[...], error_code=...).

### aether-backend/services/runner.py

Runner live/fixture planning, semantic tuning bindings, IR assembly and v2 QA/finalization.

Source size: 87 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [plan](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/runner.py:5) - FunctionDef; lines 5 to 33.
- [plan.prepare](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/runner.py:17) - FunctionDef; lines 17 to 31.
- [fixture_design](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/runner.py:36) - FunctionDef; lines 36 to 48. Offline fixtures only; live designs use the semantic and designer models.
- [construct](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/runner.py:50) - FunctionDef; lines 50 to 51.
- [run_runner](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/runner.py:53) - AsyncFunctionDef; lines 53 to 87.

### aether-backend/services/runner_qa.py

Runner real input/focus checks plus controlled collision/scoring and accelerated bounded-stream probes.

Source size: 53 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [run_browser_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/runner_qa.py:5) - FunctionDef; lines 5 to 52.
- [run_browser_qa.record](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/runner_qa.py:7) - FunctionDef; lines 7 to 7.

### aether-backend/services/semantic_intent.py

Active semantic interpretation, source grounding, capability/control feasibility and requirement-to-IR/runtime fidelity.

Source size: 331 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Requirement](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:7) - ClassDef; lines 7 to 20.
- [normalize_intent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:23) - FunctionDef; lines 23 to 68. Ground enum metadata to quoted prose; preserve the original candidate in logs. Cold terrain descriptions can use a snowy ruins renderer, but a named lake or garden remains a concrete constraint. No gameplay requirement is removed.
- [ArcadeIntent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:70) - ClassDef; lines 70 to 77.
- [Intent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:79) - ClassDef; lines 79 to 98.
- [Intent.dimensions](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:92) - FunctionDef; lines 92 to 98.
- [interpret](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:100) - FunctionDef; lines 100 to 152.
- [interpret.grounded](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:120) - FunctionDef; lines 120 to 150.
- [Capability](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:194) - ClassDef; lines 194 to 204.
- [planner_catalog](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:207) - FunctionDef; lines 207 to 220. One registry feeds interpretation, feasibility, Inspector and fidelity paths.
- [feasibility](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:222) - FunctionDef; lines 222 to 239.
- [fidelity](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/semantic_intent.py:241) - FunctionDef; lines 241 to 331. Map semantic requests to construction witnesses; only named runtime checks verify play.

### aether-backend/services/validator.py

V1 arena Pydantic validation plus objective supply/attack compatibility and code-like/URL text guards.

Source size: 87 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [ValidationResult](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/validator.py:15) - ClassDef; lines 15 to 18.
- [validate_game_ir](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/services/validator.py:29) - FunctionDef; lines 29 to 87. Validates a raw dictionary against the GameIR v1.0 schema and semantic rules. Returns a ValidationResult object with ok, spec, and human-readable error messages.

## Frontend application and configuration

### aether-frontend/eslint.config.js

Frontend source lint configuration and dist exclusion.

Source size: 22 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-frontend/postcss.config.js

PostCSS processing configuration for existing CSS stack.

Source size: 6 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-frontend/src/App.css

Existing application stylesheet; follow imports to determine active use rather than assuming all rules drive Studio.

Source size: 184 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-frontend/src/App.tsx

BrowserRouter and lazy dispatch: root/forge/studio use Studio, remaining routes load LegacyApp.

Source size: 34 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Content](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/App.tsx:5) - function; lines 5 to 27.
- [App](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/App.tsx:28) - function; lines 28 to 34.

### aether-frontend/src/LegacyApp.tsx

Older dark UI layout, sidebar/profile and Auth/Nexus/Vault/PlayGame routes; its Forge route is intercepted by App.

Source size: 134 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Landing](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/LegacyApp.tsx:13) - function variable; lines 13 to 34.
- [AppLayout](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/LegacyApp.tsx:37) - function variable; lines 37 to 128.
- [App](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/LegacyApp.tsx:130) - function; lines 130 to 132.

### aether-frontend/src/components/AdventureCanvas.tsx

Phaser AdventureScene wrapper, touch controls, React mobile status via adventure-ui events and cleanup.

Source size: 33 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [AdventureCanvas](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/AdventureCanvas.tsx:4) - function; lines 4 to 33.
- [prevent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/AdventureCanvas.tsx:19) - function variable; lines 19 to 19.

### aether-frontend/src/components/CommentsModal.tsx

Legacy comments fetch/post/delete interface using platform game IDs.

Source size: 209 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [CommentsModalProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/CommentsModal.tsx:8) - interface; lines 8 to 14.
- [CommentsModal](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/CommentsModal.tsx:16) - function variable; lines 16 to 209.
- [handler](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/CommentsModal.tsx:49) - function variable; lines 49 to 51.
- [handlePost](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/CommentsModal.tsx:56) - function variable; lines 56 to 69.
- [handleDelete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/CommentsModal.tsx:71) - function variable; lines 71 to 80.
- [formatDate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/CommentsModal.tsx:82) - function variable; lines 82 to 95.

### aether-frontend/src/components/GameCanvas.tsx

Legacy Phaser ArenaScene mount and game lifecycle wrapper.

Source size: 52 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [GameCanvasProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/GameCanvas.tsx:6) - interface; lines 6 to 8.
- [GameCanvas](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/GameCanvas.tsx:10) - function variable; lines 10 to 52.

### aether-frontend/src/components/GlassPanel.tsx

Reusable legacy visual container styling.

Source size: 32 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [GlassPanelProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/GlassPanel.tsx:4) - interface; lines 4 to 8.
- [GlassPanel](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/GlassPanel.tsx:10) - function variable; lines 10 to 32.

### aether-frontend/src/components/ManifestationCard.tsx

Legacy saved-game card and social/play/publish-style actions.

Source size: 155 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [ManifestationCardProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ManifestationCard.tsx:10) - interface; lines 10 to 12.
- [ManifestationCard](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ManifestationCard.tsx:21) - function variable; lines 21 to 155.
- [handleLike](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ManifestationCard.tsx:30) - function variable; lines 30 to 39.
- [handleShare](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ManifestationCard.tsx:41) - function variable; lines 41 to 55.

### aether-frontend/src/components/PlatformerCanvas.tsx

React lifecycle wrapper for Phaser PlatformerScene, scaling, input focus, touch controls and cleanup.

Source size: 108 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [PlatformerCanvas](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/PlatformerCanvas.tsx:4) - function; lines 4 to 108.
- [preventScroll](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/PlatformerCanvas.tsx:44) - function variable; lines 44 to 56.

### aether-frontend/src/components/ProfileModal.tsx

Legacy profile/account statistics modal.

Source size: 251 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [AnimatedNumber](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ProfileModal.tsx:18) - function variable; lines 18 to 49.
- [formatNumber](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ProfileModal.tsx:42) - function variable; lines 42 to 46.
- [StatCardProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ProfileModal.tsx:52) - interface; lines 52 to 57.
- [StatCard](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ProfileModal.tsx:59) - function variable; lines 59 to 76.
- [ProfileModal](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ProfileModal.tsx:79) - function variable; lines 79 to 251.
- [handler](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/ProfileModal.tsx:100) - function variable; lines 100 to 102.

### aether-frontend/src/components/RunnerCanvas.tsx

Custom Canvas runner mount, animation frame loop, focus/input/restart, session best and window.__runner hook.

Source size: 27 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Window](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/RunnerCanvas.tsx:5) - interface; lines 5 to 5.
- [RunnerCanvas](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/RunnerCanvas.tsx:6) - function; lines 6 to 27.
- [action](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/RunnerCanvas.tsx:9) - function variable; lines 9 to 9.
- [key](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/RunnerCanvas.tsx:13) - function variable; lines 13 to 13.
- [pointer](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/RunnerCanvas.tsx:14) - function variable; lines 14 to 14.
- [draw](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/RunnerCanvas.tsx:16) - function variable; lines 16 to 24.

### aether-frontend/src/components/Sidebar.tsx

Legacy navigation, library/history, context actions and auth/profile entry points.

Source size: 409 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [groupByDate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:23) - function; lines 23 to 48.
- [ContextMenuProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:51) - interface; lines 51 to 57.
- [ContextMenu](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:59) - function variable; lines 59 to 103.
- [handler](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:63) - function variable; lines 63 to 65.
- [GameItemProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:106) - interface; lines 106 to 109.
- [GameItem](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:111) - function variable; lines 111 to 225.
- [handleRename](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:124) - function variable; lines 124 to 130.
- [handleDelete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:132) - function variable; lines 132 to 141.
- [SectionProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:228) - interface; lines 228 to 232.
- [Section](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:234) - function variable; lines 234 to 249.
- [ProfileButtonProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:252) - interface; lines 252 to 254.
- [ProfileButton](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:256) - function variable; lines 256 to 298.
- [Sidebar](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/Sidebar.tsx:301) - function variable; lines 301 to 409.

### aether-frontend/src/components/SystemTerminal.tsx

Legacy status/terminal presentation component; not the backend worker.

Source size: 60 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [LogLevel](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/SystemTerminal.tsx:5) - type; lines 5 to 5.
- [TerminalLog](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/SystemTerminal.tsx:7) - interface; lines 7 to 12.
- [SystemTerminalProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/SystemTerminal.tsx:14) - interface; lines 14 to 16.
- [SystemTerminal](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/SystemTerminal.tsx:18) - function variable; lines 18 to 60.
- [getLevelStyle](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/components/SystemTerminal.tsx:27) - function variable; lines 27 to 34.

### aether-frontend/src/data/mockGames.ts

Static demonstration gallery metadata; displayed genre labels are not engine support promises.

Source size: 73 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [GameMetadata](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/data/mockGames.ts:1) - interface; lines 1 to 10.

### aether-frontend/src/game/ArenaScene.ts

Older v1 trusted arena runtime: seeded spawn/layout, enemy behaviors, attacks, objective win/loss, HUD and QA controls.

Source size: 1493 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [createSeededRNG](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:9) - function; lines 9 to 17.
- [ThemeVisualConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:19) - interface; lines 19 to 34.
- [getThemeVisualConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:119) - function; lines 119 to 122.
- [ArenaScene](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:124) - class; lines 124 to 1489.
- [ArenaScene.constructor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:177) - constructor; lines 177 to 179.
- [ArenaScene.isTestMode](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:181) - method; lines 181 to 184.
- [ArenaScene.getBugParam](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:186) - method; lines 186 to 191.
- [ArenaScene.init](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:193) - method; lines 193 to 246.
- [ArenaScene.create](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:248) - method; lines 248 to 627.
- [ArenaScene.updateHUD](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:629) - method; lines 629 to 644.
- [ArenaScene.handleAttack](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:646) - method; lines 646 to 665.
- [ArenaScene.fireProjectile](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:667) - method; lines 667 to 709.
- [ArenaScene.performMeleeAttack](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:711) - method; lines 711 to 738.
- [ArenaScene.handleProjectileEnemyHit](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:740) - method; lines 740 to 747.
- [ArenaScene.killEnemy](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:749) - method; lines 749 to 769.
- [ArenaScene.respawnEnemy](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:771) - method; lines 771 to 814.
- [ArenaScene.shootEnemyBullet](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:816) - method; lines 816 to 830.
- [ArenaScene.handleCollectiblePickup](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:832) - method; lines 832 to 845.
- [ArenaScene.handlePlayerHit](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:847) - method; lines 847 to 883.
- [ArenaScene.triggerGameOver](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:885) - method; lines 885 to 909.
- [ArenaScene.triggerGameWin](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:911) - method; lines 911 to 941.
- [ArenaScene.freezeAll](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:943) - method; lines 943 to 967.
- [ArenaScene.restartGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:969) - method; lines 969 to 987.
- [ArenaScene.getQAState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:993) - method; lines 993 to 1044.
- [ArenaScene.advanceTimer](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:1046) - method; lines 1046 to 1060.
- [ArenaScene.simulatePickup](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:1062) - method; lines 1062 to 1109.
- [ArenaScene.damagePlayer](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:1111) - method; lines 1111 to 1135.
- [ArenaScene.getEnemyPositions](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:1137) - method; lines 1137 to 1149.
- [ArenaScene.pauseEnemies](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:1151) - method; lines 1151 to 1160.
- [ArenaScene.update](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:1162) - method; lines 1162 to 1488.
- [ArenaScene.drawCustomShape](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/ArenaScene.ts:1195) - function variable; lines 1195 to 1206.

### aether-frontend/src/game/adventure/AdventureScene.ts

Actual zero-gravity adventure/composed-survival Phaser scene, tile/actor/collision setup, dialogue, input, combat, scheduling and UI feedback.

Source size: 379 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Sprite](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:10) - type; lines 10 to 10.
- [LiveActor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:11) - type; lines 11 to 11.
- [AdventureScene](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:14) - class; lines 14 to 379.
- [AdventureScene.questMode](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:39) - method; lines 39 to 39.
- [AdventureScene.canAttack](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:40) - method; lines 40 to 40.
- [AdventureScene.constructor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:41) - constructor; lines 41 to 41.
- [AdventureScene.init](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:42) - method; lines 42 to 47.
- [AdventureScene.preload](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:48) - method; lines 48 to 52.
- [AdventureScene.create](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:53) - method; lines 53 to 206.
- [AdventureScene.requestRestart](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:185) - function variable; lines 185 to 185.
- [AdventureScene.removeHook](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:197) - function variable; lines 197 to 200.
- [AdventureScene.cue](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:207) - method; lines 207 to 210.
- [AdventureScene.takeDamage](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:211) - method; lines 211 to 219.
- [AdventureScene.behaviorEvent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:220) - method; lines 220 to 242.
- [AdventureScene.snapshot](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:243) - method; lines 243 to 254.
- [AdventureScene.toast](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:255) - method; lines 255 to 258.
- [AdventureScene.effect](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:259) - method; lines 259 to 265.
- [AdventureScene.refresh](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:266) - method; lines 266 to 274.
- [AdventureScene.emitUI](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:275) - method; lines 275 to 282.
- [AdventureScene.pressed](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:283) - method; lines 283 to 287.
- [AdventureScene.showDialogue](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:288) - method; lines 288 to 290.
- [AdventureScene.advanceDialogue](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:291) - method; lines 291 to 296.
- [AdventureScene.update](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/AdventureScene.ts:297) - method; lines 297 to 378.

### aether-frontend/src/game/adventure/art.ts

Art preloading, authored directional animation registration, collision/origin alignment and terrain role-to-frame mapping.

Source size: 54 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [preloadArt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/art.ts:4) - function; lines 4 to 7.
- [registerAnimations](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/art.ts:9) - function; lines 9 to 14.
- [applyAsset](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/art.ts:16) - function; lines 16 to 23.
- [animateActor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/art.ts:25) - function; lines 25 to 32.
- [actorVisual](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/art.ts:34) - function; lines 34 to 38.
- [terrainFrames](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/art.ts:40) - function; lines 40 to 54.
- [path](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/art.ts:42) - function variable; lines 42 to 42.

### aether-frontend/src/game/adventure/behaviors.ts

Seeded bounded BehaviorWorld spawn/attack scheduler and connected body-clearance spawn candidate generation.

Source size: 66 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [AttackSequence](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:2) - type; lines 2 to 2.
- [EnemyArchetype](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:3) - type; lines 3 to 3.
- [SpawnRule](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:4) - type; lines 4 to 4.
- [Gameplay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:5) - type; lines 5 to 5.
- [BehaviorEnemy](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:6) - type; lines 6 to 6.
- [BehaviorEvent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:7) - type; lines 7 to 7.
- [BehaviorWorld](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:9) - class; lines 9 to 55.
- [BehaviorWorld.constructor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:20) - constructor; lines 20 to 22.
- [BehaviorWorld.random](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:23) - method; lines 23 to 23.
- [BehaviorWorld.remove](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:24) - method; lines 24 to 24.
- [BehaviorWorld.advance](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:25) - method; lines 25 to 54.
- [BehaviorWorld.send](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:27) - function variable; lines 27 to 27.
- [spawnPositions](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:57) - function; lines 57 to 66.
- [open](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/behaviors.ts:59) - function variable; lines 59 to 59.

### aether-frontend/src/game/adventure/regions.ts

Returns the highest-priority containing biome by reverse region order.

Source size: 3 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [biomeAt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/regions.ts:3) - function; lines 3 to 3.

### aether-frontend/src/game/adventure/state.ts

Pure inventory, event sets, sequential quest/delivery/unlock/area state and restart initialization.

Source size: 84 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [AdventureState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:4) - class; lines 4 to 84.
- [AdventureState.constructor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:19) - constructor; lines 19 to 19.
- [AdventureState.current](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:20) - method; lines 20 to 20.
- [AdventureState.objective](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:21) - method; lines 21 to 26.
- [AdventureState.states](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:27) - method; lines 27 to 27.
- [AdventureState.settle](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:28) - method; lines 28 to 39.
- [AdventureState.pickup](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:40) - method; lines 40 to 46.
- [AdventureState.defeat](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:47) - method; lines 47 to 47.
- [AdventureState.explore](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:48) - method; lines 48 to 48.
- [AdventureState.interact](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:49) - method; lines 49 to 73.
- [AdventureState.canLeave](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:74) - method; lines 74 to 76.
- [AdventureState.leave](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/state.ts:77) - method; lines 77 to 83.

### aether-frontend/src/game/adventure/types.ts

Frontend adventure/area/actor/quest/art/UI types and references to composed gameplay types.

Source size: 24 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [BiomeRegion](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:2) - type; lines 2 to 2.
- [Dialogue](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:3) - type; lines 3 to 3.
- [Actor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:4) - type; lines 4 to 8.
- [Goal](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:9) - type; lines 9 to 9.
- [Area](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:10) - type; lines 10 to 10.
- [AdventureIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:11) - type; lines 11 to 17.
- [AdventureUI](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:18) - type; lines 18 to 18.
- [TextureAsset](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:19) - type; lines 19 to 20.
- [AssetVisual](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:21) - type; lines 21 to 21.
- [AdventureArt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/adventure/types.ts:22) - type; lines 22 to 24.

### aether-frontend/src/game/feedback.ts

Shared procedural impact/defeat/collect/activate/windup cues and counters.

Source size: 10 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [feedback](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/feedback.ts:4) - function; lines 4 to 10.

### aether-frontend/src/game/gameir.ts

Frontend v1 arena TypeScript types; some string unions are wider than backend enums.

Source size: 73 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [GameGenre](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:7) - type; lines 7 to 7.
- [GameTheme](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:9) - type; lines 9 to 9.
- [AttackMode](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:11) - type; lines 11 to 11.
- [PlayerConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:13) - interface; lines 13 to 17.
- [EnemyType](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:19) - type; lines 19 to 19.
- [EnemyConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:21) - interface; lines 21 to 25.
- [CollectibleConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:27) - interface; lines 27 to 30.
- [ObjectiveType](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:32) - type; lines 32 to 32.
- [ObjectiveConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:34) - interface; lines 34 to 37.
- [ArenaLayout](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:39) - type; lines 39 to 39.
- [ShapeType](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:41) - type; lines 41 to 41.
- [VisualOverrides](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:43) - interface; lines 43 to 50.
- [ControlsConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:52) - interface; lines 52 to 56.
- [GameIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/gameir.ts:58) - interface; lines 58 to 73.

### aether-frontend/src/game/platformer/PlatformerScene.ts

Actual platformer/boss runtime: loading, world/physics, movement, interactions, AI, damage, HUD, transitions, restart and test hooks.

Source size: 942 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [PlatformerScene](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:10) - class; lines 10 to 942.
- [PlatformerScene.constructor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:67) - constructor; lines 67 to 69.
- [PlatformerScene.init](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:70) - method; lines 70 to 102.
- [PlatformerScene.preload](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:103) - method; lines 103 to 115.
- [PlatformerScene.create](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:116) - method; lines 116 to 550.
- [PlatformerScene.stepPlatforms](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:119) - function variable; lines 119 to 119.
- [PlatformerScene.requestRestart](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:481) - function variable; lines 481 to 481.
- [PlatformerScene.goalStates](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:551) - method; lines 551 to 556.
- [PlatformerScene.updateHUD](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:557) - method; lines 557 to 574.
- [PlatformerScene.isGrounded](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:575) - method; lines 575 to 580.
- [PlatformerScene.stepPlatforms](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:581) - method; lines 581 to 594.
- [PlatformerScene.hitEnemy](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:595) - method; lines 595 to 613.
- [PlatformerScene.shootPlayer](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:614) - method; lines 614 to 620.
- [PlatformerScene.activateTrigger](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:621) - method; lines 621 to 635.
- [PlatformerScene.createInteraction](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:636) - method; lines 636 to 674.
- [PlatformerScene.burst](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:675) - method; lines 675 to 690.
- [PlatformerScene.damage](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:691) - method; lines 691 to 698.
- [PlatformerScene.finish](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:699) - method; lines 699 to 712.
- [PlatformerScene.snapshot](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:713) - method; lines 713 to 757.
- [PlatformerScene.update](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/PlatformerScene.ts:758) - method; lines 758 to 941.

### aether-frontend/src/game/platformer/behaviors.ts

Pure level-setting merge, icicle-state, basic enemy, exit-animation and transition decisions.

Source size: 37 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [resolveLevel](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/behaviors.ts:4) - function; lines 4 to 9.
- [IcicleState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/behaviors.ts:10) - type; lines 10 to 10.
- [iciclePhase](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/behaviors.ts:11) - function; lines 11 to 16.
- [enemyDecision](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/behaviors.ts:18) - function; lines 18 to 29.
- [indicatorAnimation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/behaviors.ts:31) - function; lines 31 to 33.
- [exitDecision](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/behaviors.ts:35) - function; lines 35 to 37.

### aether-frontend/src/game/platformer/gameplay.ts

Pure progress/link/objective engine, trigger sensors, bounded platform motion, enemy FSM and boss FSM.

Source size: 105 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Progress](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:5) - type; lines 5 to 5.
- [emptyProgress](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:6) - function variable; lines 6 to 6.
- [Gameplay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:7) - class; lines 7 to 35.
- [Gameplay.constructor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:10) - constructor; lines 10 to 13.
- [Gameplay.emit](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:14) - method; lines 14 to 25.
- [Gameplay.conditions](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:26) - method; lines 26 to 34.
- [triggerReady](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:37) - function; lines 37 to 46.
- [platformPosition](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:48) - function; lines 48 to 52.
- [EnemyPhase](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:54) - type; lines 54 to 54.
- [EnemyMemory](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:55) - interface; lines 55 to 55.
- [enemyStep](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:56) - function; lines 56 to 87.
- [bossStep](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/gameplay.ts:90) - function; lines 90 to 105.

### aether-frontend/src/game/platformer/types.ts

Frontend platformer design/runtime/job response interfaces; compile-time shapes, not runtime JSON validation.

Source size: 86 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [BossEncounter](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/types.ts:1) - interface; lines 1 to 1.
- [Platform](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/types.ts:2) - interface; lines 2 to 11.
- [Motion](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/types.ts:12) - interface; lines 12 to 12.
- [EnemyConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/types.ts:13) - interface; lines 13 to 13.
- [Goal](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/types.ts:14) - interface; lines 14 to 14.
- [BehaviorLink](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/types.ts:15) - interface; lines 15 to 15.
- [Entity](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/types.ts:16) - interface; lines 16 to 30.
- [PlatformerIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/types.ts:31) - interface; lines 31 to 67.
- [StudioJob](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/platformer/types.ts:68) - interface; lines 68 to 86.

### aether-frontend/src/game/qaHook.ts

Legacy QA hook/state TypeScript definitions, including mutable controlled test operations.

Source size: 56 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [PlayerState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/qaHook.ts:6) - interface; lines 6 to 9.
- [EnemyPosition](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/qaHook.ts:11) - interface; lines 11 to 14.
- [HUDState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/qaHook.ts:16) - interface; lines 16 to 20.
- [GameState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/qaHook.ts:22) - interface; lines 22 to 38.
- [AetherGameHook](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/qaHook.ts:40) - interface; lines 40 to 50.
- [Window](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/qaHook.ts:53) - interface; lines 53 to 55.

### aether-frontend/src/game/runner/challenges.ts

Seeded motif stream, ballistic ground bounds, low/high-speed flap beam search and bounded local construction correction.

Source size: 116 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [jumpEnvelope](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:3) - function; lines 3 to 8.
- [FlightState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:9) - type; lines 9 to 9.
- [reachableGate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:13) - function; lines 13 to 34.
- [ChallengeStream](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:37) - class; lines 37 to 116.
- [ChallengeStream.constructor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:40) - constructor; lines 40 to 40.
- [ChallengeStream.speedBound](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:41) - method; lines 41 to 47.
- [ChallengeStream.populate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:48) - method; lines 48 to 57.
- [ChallengeStream.restDistance](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:58) - method; lines 58 to 62.
- [ChallengeStream.phrase](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:63) - method; lines 63 to 115.
- [ChallengeStream.r](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/challenges.ts:64) - function variable; lines 64 to 64.

### aether-frontend/src/game/runner/presentation.ts

ArcadePainter themes, atlas/scene roles, parallax, player poses, obstacles and visual feedback.

Source size: 98 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [ArcadePainter](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/presentation.ts:13) - class; lines 13 to 98.
- [ArcadePainter.constructor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/presentation.ts:15) - constructor; lines 15 to 21.
- [ArcadePainter.tile](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/presentation.ts:22) - method; lines 22 to 25.
- [ArcadePainter.draw](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/presentation.ts:26) - method; lines 26 to 97.

### aether-frontend/src/game/runner/world.ts

Runner state and 120 Hz simulation, seeded RNG, jump/flap, scoring, collision, cleanup and restart.

Source size: 34 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [RunnerIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:2) - type; lines 2 to 2.
- [ChallengeDesign](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:3) - type; lines 3 to 3.
- [Obstacle](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:4) - type; lines 4 to 4.
- [RunnerWorld](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:6) - class; lines 6 to 34.
- [RunnerWorld.constructor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:9) - constructor; lines 9 to 9.
- [RunnerWorld.restart](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:10) - method; lines 10 to 10.
- [RunnerWorld.random](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:11) - method; lines 11 to 11.
- [RunnerWorld.action](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:12) - method; lines 12 to 12.
- [RunnerWorld.populate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:13) - method; lines 13 to 20.
- [RunnerWorld.tick](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:21) - method; lines 21 to 21.
- [RunnerWorld.step](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/runner/world.ts:22) - method; lines 22 to 33.

### aether-frontend/src/game/savedDemos.ts

Bundled saved arena demo specs, QA/events and metadata for explicitly offline replay.

Source size: 1163 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [SavedDemo](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/savedDemos.ts:8) - interface; lines 8 to 25.
- [getSavedDemo](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/game/savedDemos.ts:1159) - function; lines 1159 to 1163.

### aether-frontend/src/index.css

Global base/legacy typography and theme styles imported at browser startup.

Source size: 61 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-frontend/src/lib/api.ts

Legacy local auth, public/library/profile/social HTTP helpers and response types.

Source size: 199 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [getHeaders](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:3) - function; lines 3 to 11.
- [GameData](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:15) - interface; lines 15 to 32.
- [UserStats](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:34) - interface; lines 34 to 41.
- [UserProfile](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:43) - interface; lines 43 to 50.
- [CommentData](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:52) - interface; lines 52 to 59.
- [AuthResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:61) - interface; lines 61 to 66.
- [registerUser](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:70) - function; lines 70 to 81.
- [loginUser](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:83) - function; lines 83 to 94.
- [fetchLibrary](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:98) - function; lines 98 to 104.
- [fetchPublicGames](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:106) - function; lines 106 to 112.
- [updateGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:114) - function; lines 114 to 126.
- [deleteGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:128) - function; lines 128 to 134.
- [toggleLike](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:138) - function; lines 138 to 145.
- [checkLiked](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:147) - function; lines 147 to 154.
- [fetchComments](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:156) - function; lines 156 to 162.
- [postComment](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:164) - function; lines 164 to 172.
- [deleteComment](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:174) - function; lines 174 to 180.
- [shareGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:182) - function; lines 182 to 189.
- [fetchProfile](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/api.ts:193) - function; lines 193 to 199.

### aether-frontend/src/lib/apiClient.ts

Legacy v1 game create/status/spec/QA/events HTTP client and explicit mock switch. Active Studio has its own request helper.

Source size: 194 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [createGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/apiClient.ts:28) - function; lines 28 to 57.
- [getGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/apiClient.ts:63) - function; lines 63 to 86.
- [getSpec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/apiClient.ts:92) - function; lines 92 to 115.
- [getQa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/apiClient.ts:121) - function; lines 121 to 144.
- [getEvents](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/apiClient.ts:150) - function; lines 150 to 194.

### aether-frontend/src/lib/mockApi.ts

Frontend-only fake v1 lifecycle and sample response contracts for isolated UI development.

Source size: 536 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [GameStatus](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:4) - type; lines 4 to 13.
- [QACheck](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:15) - interface; lines 15 to 24.
- [QAReport](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:26) - interface; lines 26 to 33.
- [GameEvent](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:35) - interface; lines 35 to 51.
- [GameStatusResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:53) - interface; lines 53 to 78.
- [CreateGameResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:80) - interface; lines 80 to 87.
- [MockGameEntry](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:89) - interface; lines 89 to 101.
- [persistGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:109) - function; lines 109 to 115.
- [restoreGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:117) - function; lines 117 to 132.
- [buildSpecFromPrompt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:137) - function; lines 137 to 207.
- [buildPassingChecks](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:209) - function; lines 209 to 226.
- [buildFailingChecks](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:228) - function; lines 228 to 250.
- [getStageIndex](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:269) - function; lines 269 to 273.
- [createGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:275) - function; lines 275 to 352.
- [getGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:354) - function; lines 354 to 429.
- [getSpec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:431) - function; lines 431 to 439.
- [getQa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:441) - function; lines 441 to 454.
- [getEvents](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/mockApi.ts:456) - function; lines 456 to 536.

### aether-frontend/src/lib/supabase.ts

Supabase client configuration scaffold. Current Auth.tsx does not call it for sign-in.

Source size: 6 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-frontend/src/lib/utils.ts

Small CSS class merging utility.

Source size: 6 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [cn](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/lib/utils.ts:4) - function; lines 4 to 6.

### aether-frontend/src/main.tsx

Browser entry point. Imports global CSS and mounts App under React StrictMode.

Source size: 10 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-frontend/src/pages/Auth.tsx

Legacy local login/register form that calls lib/api.ts and updates the auth store.

Source size: 216 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Auth](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Auth.tsx:8) - function variable; lines 8 to 216.
- [handleSubmit](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Auth.tsx:19) - function variable; lines 19 to 43.

### aether-frontend/src/pages/Forge.tsx

Legacy v1 generation laboratory, polling/events/QA/trace, saved demos and fallback presentation.

Source size: 962 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [PromptChip](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:26) - interface; lines 26 to 29.
- [getFriendlyErrorMessage](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:84) - function; lines 84 to 117.
- [Forge](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:119) - function variable; lines 119 to 962.
- [stopPolling](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:158) - function variable; lines 158 to 163.
- [handlePoll](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:165) - function variable; lines 165 to 219.
- [startPolling](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:221) - function variable; lines 221 to 227.
- [handleCreate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:235) - function variable; lines 235 to 276.
- [handleRetry](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:278) - function variable; lines 278 to 286.
- [handleSelectChip](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:288) - function variable; lines 288 to 292.
- [handleLoadSavedDemo](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:294) - function variable; lines 294 to 311.
- [getStageState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Forge.tsx:314) - function variable; lines 314 to 339.

### aether-frontend/src/pages/Nexus.tsx

Legacy public saved-game gallery/social presentation; not automatic v2 job publication.

Source size: 92 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Nexus](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Nexus.tsx:8) - function variable; lines 8 to 92.

### aether-frontend/src/pages/PlayGame.tsx

Legacy arena play route, sample/fallback/spec loading, GameCanvas, HUD and restart UI.

Source size: 299 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [PlayGame](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/PlayGame.tsx:19) - function variable; lines 19 to 299.

### aether-frontend/src/pages/Studio.tsx

Active landing/workspace/play route. Prompt state, live/fixture submission, polling, samples, family canvas selection, design view and Inspector/export.

Source size: 890 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [GeneratedIR](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:29) - type; lines 29 to 29.
- [request](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:64) - function; lines 64 to 80.
- [Brand](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:81) - function; lines 81 to 88.
- [Landing](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:89) - function; lines 89 to 236.
- [Workspace](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:238) - function; lines 238 to 880.
- [close](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:274) - function variable; lines 274 to 276.
- [poll](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:304) - function; lines 304 to 337.
- [reverify](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:344) - function; lines 344 to 353.
- [generate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:354) - function; lines 354 to 376.
- [example](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:377) - function; lines 377 to 386.
- [Studio](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Studio.tsx:881) - function; lines 881 to 890.

### aether-frontend/src/pages/Vault.tsx

Legacy user profile/library/dashboard actions and statistics.

Source size: 311 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [AnimatedNumber](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Vault.tsx:14) - function variable; lines 14 to 44.
- [formatNumber](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Vault.tsx:37) - function variable; lines 37 to 41.
- [StatTileProps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Vault.tsx:47) - interface; lines 47 to 52.
- [StatTile](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Vault.tsx:54) - function variable; lines 54 to 71.
- [GameRow](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Vault.tsx:81) - function variable; lines 81 to 148.
- [Vault](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Vault.tsx:151) - function variable; lines 151 to 311.
- [handleLogout](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/pages/Vault.tsx:168) - function variable; lines 168 to 171.

### aether-frontend/src/pages/studio.css

Active Studio/landing layout, theme, responsive behavior, preview expansion and Inspector styling.

Source size: 1571 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-frontend/src/store/sidebarStore.ts

Legacy sidebar open/history/profile UI state.

Source size: 99 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [SidebarState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/store/sidebarStore.ts:5) - interface; lines 5 to 28.

### aether-frontend/src/store/store.ts

Legacy Zustand in-memory user/token store and logout.

Source size: 21 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [User](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/store/store.ts:3) - interface; lines 3 to 7.
- [AuthState](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/src/store/store.ts:9) - interface; lines 9 to 14.

### aether-frontend/tailwind.config.js

Legacy Tailwind content/theme utilities configuration.

Source size: 25 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-frontend/vite.config.ts

React Vite plugin, loopback dev host and /api proxy to the configured backend.

Source size: 8 lines including whitespace/comments. This is not an authorship or effort metric.

## Tests

### aether-backend/tests/__init__.py

Python package marker; exposes package structure rather than implementing a game mechanic.

Source size: 1 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-backend/tests/test_adventure.py

Regression tests for adventure. Named test definitions in the companion atlas identify the cases.

Source size: 120 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [test_genre_dispatch_preserves_platformer](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:11) - FunctionDef; lines 11 to 14. genre dispatch preserves platformer
- [test_prompt_composition_and_resources](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:17) - FunctionDef; lines 17 to 25. prompt composition and resources
- [test_seeded_maps_have_reachable_destinations](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:29) - FunctionDef; lines 29 to 36. seeded maps have reachable destinations
- [test_schema_rejects_missing_targets_wrong_types_and_peaceful_enemies](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:39) - FunctionDef; lines 39 to 48. schema rejects missing targets wrong types and peaceful enemies
- [test_missing_connectivity_and_resource_order_fail](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:51) - FunctionDef; lines 51 to 57. missing connectivity and resource order fail
- [test_asset_checksums](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:60) - FunctionDef; lines 60 to 61. asset checksums
- [test_delivery_guard_requires_every_distinct_collected_item](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:64) - FunctionDef; lines 64 to 77. delivery guard requires every distinct collected item
- [test_sealed_passage_physically_separates_final_treasure](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:80) - FunctionDef; lines 80 to 85. sealed passage physically separates final treasure
- [test_adventure_api_uses_existing_artifacts_and_reverification](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:88) - FunctionDef; lines 88 to 105. adventure api uses existing artifacts and reverification
- [test_live_planner_uses_provider_and_validates_dialogue_targets](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:108) - FunctionDef; lines 108 to 120. live planner uses provider and validates dialogue targets
- [test_live_planner_uses_provider_and_validates_dialogue_targets.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:112) - ClassDef; lines 112 to 115.
- [test_live_planner_uses_provider_and_validates_dialogue_targets.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure.py:113) - FunctionDef; lines 113 to 115.

### aether-backend/tests/test_adventure_assets.py

Regression tests for adventure assets. Named test definitions in the companion atlas identify the cases.

Source size: 58 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [test_catalog_dimensions_hashes_animation_frames_and_categories](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure_assets.py:10) - FunctionDef; lines 10 to 14. catalog dimensions hashes animation frames and categories
- [test_invalid_or_empty_animation_frames_fail_integrity](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure_assets.py:17) - FunctionDef; lines 17 to 23. invalid or empty animation frames fail integrity
- [test_semantic_selection_is_seeded_coherent_and_combat_optional](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure_assets.py:26) - FunctionDef; lines 26 to 36. semantic selection is seeded coherent and combat optional
- [test_tiny_forest_theme_and_whole_game_fallback](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure_assets.py:39) - FunctionDef; lines 39 to 48. tiny forest theme and whole game fallback
- [test_export_allowlist_rejects_unreviewed_licenses_and_mixed_styles](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_adventure_assets.py:51) - FunctionDef; lines 51 to 58. export allowlist rejects unreviewed licenses and mixed styles

### aether-backend/tests/test_bench_runner.py

Tests for AETHER Benchmark Tooling and Runner. Verifies metrics calculation, artifact generation, and banner behaviors with fake providers.

Source size: 267 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [FakeBenchProvider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_bench_runner.py:17) - ClassDef; lines 17 to 82. Deterministic fake provider for fast offline unit testing of benchmark tooling.
- [FakeBenchProvider.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_bench_runner.py:20) - FunctionDef; lines 20 to 25.
- [FakeBenchProvider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_bench_runner.py:27) - FunctionDef; lines 27 to 82.
- [test_bench_runner_with_fake_provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_bench_runner.py:85) - FunctionDef; lines 85 to 114. Benchmark runner processes all prompts, computes metrics, and outputs artifacts.
- [test_bench_runner_with_mock_provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_bench_runner.py:117) - FunctionDef; lines 117 to 133. When using MockModelProvider, output sets provider='mock' and generates valid report.
- [test_latency_stats_and_status_distinction](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_bench_runner.py:136) - FunctionDef; lines 136 to 267. Verifies that: 1. Latency median and max are computed ONLY over calls that returned a model response. 2. Failed calls before response (HTTP/timeout) are excluded from latency stats. 3. 'not run' is reported distinctly from 'validation failed'. 4. Denominators and skipped prompts are explicitly recorded.
- [test_latency_stats_and_status_distinction.FailureModesProvider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_bench_runner.py:146) - ClassDef; lines 146 to 181.
- [test_latency_stats_and_status_distinction.FailureModesProvider.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_bench_runner.py:147) - FunctionDef; lines 147 to 148.
- [test_latency_stats_and_status_distinction.FailureModesProvider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_bench_runner.py:150) - FunctionDef; lines 150 to 181.

### aether-backend/tests/test_campaign.py

Iteration 3 contracts and deterministic progression; no provider calls.

Source size: 100 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [build](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:11) - FunctionDef; lines 11 to 14.
- [test_count_phrases_and_determinism](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:18) - FunctionDef; lines 18 to 23. count phrases and determinism
- [test_ice_introduction_development_combination](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:26) - FunctionDef; lines 26 to 35. ice introduction development combination
- [test_model_levels_override_global_mechanics_and_objectives](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:38) - FunctionDef; lines 38 to 54. model levels override global mechanics and objectives
- [test_invalid_level_count_is_rejected](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:57) - FunctionDef; lines 57 to 62. invalid level count is rejected
- [test_scoped_exclusion_preserves_later_encounters](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:65) - FunctionDef; lines 65 to 71. scoped exclusion preserves later encounters
- [test_fixture_respects_reversed_mechanic_introduction](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:74) - FunctionDef; lines 74 to 77. fixture respects reversed mechanic introduction
- [test_optional_collectibles_keep_support_and_are_never_required](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:80) - FunctionDef; lines 80 to 88. optional collectibles keep support and are never required
- [test_later_objective_and_exit_failures_are_not_hidden](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:91) - FunctionDef; lines 91 to 94. later objective and exit failures are not hidden
- [test_ice_campaign_routes_across_seeds](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_campaign.py:98) - FunctionDef; lines 98 to 100. ice campaign routes across seeds

### aether-backend/tests/test_eval.py

Unit tests for the Phase 5 evaluation harness (scripts/run_eval.py). Tests budget stopping, quota 429 stopping with partial results, not-run vs failed accounting, and mock banner behavior.

Source size: 377 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [MockFakeProvider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:28) - ClassDef; lines 28 to 69. Configurable fake provider for evaluation harness tests.
- [MockFakeProvider.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:31) - FunctionDef; lines 31 to 35.
- [MockFakeProvider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:37) - FunctionDef; lines 37 to 69.
- [test_eval_budget_stop](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:72) - FunctionDef; lines 72 to 108. Budget stop test: Harness must stop before starting any prompt that would exceed max_requests, and mark all remaining prompts as 'not run (budget)'.
- [test_eval_quota_429_stop](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:111) - FunctionDef; lines 111 to 156. Quota 429 fast-fail test: On quota 429, the harness must halt the run, mark the run status as 'incomplete', save partial results, and mark remaining prompts as not run.
- [test_eval_accounting_denominators](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:159) - FunctionDef; lines 159 to 188. Accounting test: Verify that 'not run' and 'provider_error' are separate from 'validation failed', and latency and validation rates are computed ONLY over prompts that received a model response.
- [test_eval_mock_banner](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:191) - FunctionDef; lines 191 to 215. Mock banner test: Verifies that running in mock mode outputs the required banner and writes provider='mock' everywhere.
- [test_eval_refuses_real_without_flag](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:218) - FunctionDef; lines 218 to 226. Real flag enforcement test: If MODEL_PROVIDER is not mock and --real is omitted, run_evaluation must refuse to run.
- [test_eval_honest_limitations_latency_and_ids](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:229) - FunctionDef; lines 229 to 264. Verifies: 1. Limitation honesty is computed ONLY over prompts with expect_limitation=True. 2. Non-limitation prompts that disclosed limitations are separately counted. 3. Min, max, and median latency are computed. 4. filter_ids (--ids) accurately selects specific prompts.
- [test_eval_timeout_continues_next_prompt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:267) - FunctionDef; lines 267 to 307. Timeout handling test: A model timeout must be recorded as provider_error for that prompt, and the harness must NOT halt; it continues with subsequent prompts.
- [test_eval_http_503_continues_next_prompt](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:310) - FunctionDef; lines 310 to 344. 503 error handling test: A 503 Service Unavailable error must be recorded as provider_error for that prompt, and the harness continues with subsequent prompts.
- [test_eval_configurable_timeout](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_eval.py:347) - FunctionDef; lines 347 to 375. Configurable timeout test: Verify that timeout parameter or MODEL_TIMEOUT_SECONDS sets request_timeout_seconds and appears in the artifact header.

### aether-backend/tests/test_game_ir.py

Unit and contract tests for GameIR v1.0 and Validator service. Validates frontend sample JSON specifications and negative boundary conditions.

Source size: 173 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [sample_collect_json](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:18) - FunctionDef; lines 18 to 22.
- [sample_survive_json](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:26) - FunctionDef; lines 26 to 30.
- [test_sample_gameir_passes_unchanged](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:33) - FunctionDef; lines 33 to 40. The default Wizard Crystal Rush sample must pass validation completely.
- [test_sample_survive_passes_unchanged](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:43) - FunctionDef; lines 43 to 50. The survival demo sample must pass validation completely.
- [test_out_of_range_speed_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:53) - FunctionDef; lines 53 to 65. Move speed outside [100, 300] must fail validation.
- [test_too_many_enemies_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:68) - FunctionDef; lines 68 to 77. More than 2 enemy types must fail validation.
- [test_enemy_type_invalid_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:80) - FunctionDef; lines 80 to 85. Unsupported enemy type like 'teleporter' must fail schema validation.
- [test_unknown_objective_type_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:88) - FunctionDef; lines 88 to 93. An unrecognised objective type must fail validation.
- [test_unknown_key_rejected](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:96) - FunctionDef; lines 96 to 101. Unapproved arbitrary keys must be rejected because extra='forbid'.
- [test_target_greater_than_collectibles_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:104) - FunctionDef; lines 104 to 110. Semantic check: collect target greater than available collectibles must fail.
- [test_premise_with_medieval_castle_passes](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:113) - FunctionDef; lines 113 to 117. A natural language premise containing 'a medieval castle' must pass without false positive alarms.
- [test_url_or_code_in_premise_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:120) - FunctionDef; lines 120 to 150. Safety check: URL or code injection patterns in premise must fail.
- [test_apply_patch_clamps_values](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_game_ir.py:153) - FunctionDef; lines 153 to 173. apply_patch must clamp out-of-range tuning values to legal contract boundaries.

### aether-backend/tests/test_gameplay_systems.py

Focused composition, safety and campaign tests. No live provider requests.

Source size: 152 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [build](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:15) - FunctionDef; lines 15 to 18.
- [test_prompt_components_are_distinct_and_serializable](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:22) - FunctionDef; lines 22 to 39. prompt components are distinct and serializable
- [test_switch_sources_precede_doors_and_exit_requires_unlock](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:42) - FunctionDef; lines 42 to 47. switch sources precede doors and exit requires unlock
- [test_registered_trigger_modes](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:55) - FunctionDef; lines 55 to 58. registered trigger modes
- [test_explicit_per_level_composition_and_campaign_targets](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:61) - FunctionDef; lines 61 to 75. explicit per level composition and campaign targets
- [test_invalid_ids_target_kinds_and_generated_code_are_rejected](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:78) - FunctionDef; lines 78 to 87. invalid ids target kinds and generated code are rejected
- [test_impossible_objective_and_switch_order_do_not_silently_substitute](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:90) - FunctionDef; lines 90 to 95. impossible objective and switch order do not silently substitute
- [test_timers_and_vertical_platform_configuration](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:98) - FunctionDef; lines 98 to 104. timers and vertical platform configuration
- [test_enemy_selection_and_safe_parameters](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:108) - FunctionDef; lines 108 to 113. enemy selection and safe parameters
- [test_requested_enemy_families_are_composed_without_overwriting_each_other](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:116) - FunctionDef; lines 116 to 118. requested enemy families are composed without overwriting each other
- [test_stomp_objectives_keep_an_unobstructed_attack_column](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:121) - FunctionDef; lines 121 to 125. stomp objectives keep an unobstructed attack column
- [test_target_specific_enemy_cohorts_and_component_exclusions](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:128) - FunctionDef; lines 128 to 135. target specific enemy cohorts and component exclusions
- [test_one_based_model_indices_are_corrected_with_inspectable_evidence](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:138) - FunctionDef; lines 138 to 144. one based model indices are corrected with inspectable evidence
- [test_specific_projectile_interaction_evidence_verifies_generic_switches_without_hiding_failures](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_gameplay_systems.py:147) - FunctionDef; lines 147 to 152. specific projectile interaction evidence verifies generic switches without hiding failures

### aether-backend/tests/test_iteration10.py

Captured production failures and general dependency/fidelity regressions.

Source size: 185 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [captured](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:14) - FunctionDef; lines 14 to 15.
- [replay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:17) - FunctionDef; lines 17 to 34.
- [replay.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:21) - ClassDef; lines 21 to 26.
- [replay.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:23) - FunctionDef; lines 23 to 26.
- [test_captured_production_handoffs_no_additional_model_calls](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:37) - FunctionDef; lines 37 to 60. captured production handoffs no additional model calls
- [test_invalid_dependency_cannot_cross_schema_boundary](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:62) - FunctionDef; lines 62 to 69. invalid dependency cannot cross schema boundary
- [test_dependency_repair_generalizes_to_different_lengths_and_indices](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:72) - FunctionDef; lines 72 to 78. dependency repair generalizes to different lengths and indices
- [test_same_area_quest_dependencies_reorder_without_deleting_targets](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:80) - FunctionDef; lines 80 to 92. same area quest dependencies reorder without deleting targets
- [test_biomes_do_not_corrupt_unrelated_constraints_or_remove_exclusions](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:94) - FunctionDef; lines 94 to 100. biomes do not corrupt unrelated constraints or remove exclusions
- [test_presentation_limitations_do_not_mask_missing_gameplay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:102) - FunctionDef; lines 102 to 107. presentation limitations do not mask missing gameplay
- [test_guardian_reports_actual_unsupported_shield_and_traversal_not_control_error](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:109) - FunctionDef; lines 109 to 115. guardian reports actual unsupported shield and traversal not control error
- [test_survival_layouts_connected_safe_and_seeded](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:118) - FunctionDef; lines 118 to 128. survival layouts connected safe and seeded
- [test_laboratory_numeric_constraints_and_spatial_prompt_fidelity](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:130) - FunctionDef; lines 130 to 138. laboratory numeric constraints and spatial prompt fidelity
- [test_fresh_gemini_abbreviated_quote_recovers_original_words](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:140) - FunctionDef; lines 140 to 151. fresh gemini abbreviated quote recovers original words
- [test_fresh_gemini_abbreviated_quote_recovers_original_words.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:144) - ClassDef; lines 144 to 147.
- [test_fresh_gemini_abbreviated_quote_recovers_original_words.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:145) - FunctionDef; lines 145 to 147.
- [test_explicit_exclusions_cannot_be_marked_unsupported_or_optional](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:153) - FunctionDef; lines 153 to 160. explicit exclusions cannot be marked unsupported or optional
- [test_requirement_identity_survives_persisted_http_generation_and_reverification](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:162) - FunctionDef; lines 162 to 185. requirement identity survives persisted http generation and reverification
- [test_requirement_identity_survives_persisted_http_generation_and_reverification.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:168) - ClassDef; lines 168 to 173.
- [test_requirement_identity_survives_persisted_http_generation_and_reverification.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration10.py:170) - FunctionDef; lines 170 to 173.

### aether-backend/tests/test_iteration6.py

Acceptance cases and geometry invariants across seeds, without provider calls.

Source size: 107 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [flood](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration6.py:11) - FunctionDef; lines 11 to 19.
- [test_acceptance_geometry_across_seeds](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration6.py:23) - FunctionDef; lines 23 to 41. acceptance geometry across seeds
- [test_contrasting_prompt_relationships](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration6.py:44) - FunctionDef; lines 44 to 54. contrasting prompt relationships
- [test_unreachable_nonobjective_key_cannot_be_conjured_by_validation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration6.py:57) - FunctionDef; lines 57 to 64. unreachable nonobjective key cannot be conjured by validation
- [test_builder_accepts_design_actor_counts_not_only_acceptance_templates](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration6.py:67) - FunctionDef; lines 67 to 76. builder accepts design actor counts not only acceptance templates
- [test_live_outdoor_return_loop_normalization_preserves_raw_and_quest_order](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration6.py:79) - FunctionDef; lines 79 to 98. live outdoor return loop normalization preserves raw and quest order
- [test_live_outdoor_return_loop_normalization_preserves_raw_and_quest_order.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration6.py:86) - ClassDef; lines 86 to 89.
- [test_live_outdoor_return_loop_normalization_preserves_raw_and_quest_order.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration6.py:87) - FunctionDef; lines 87 to 89.
- [test_village_landmark_stays_in_the_settlement](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration6.py:101) - FunctionDef; lines 101 to 107. village landmark stays in the settlement

### aether-backend/tests/test_iteration7.py

Regression tests for iteration7. Named test definitions in the companion atlas identify the cases.

Source size: 99 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [test_routing](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:12) - FunctionDef; lines 12 to 12. routing
- [test_boss_fidelity](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:14) - FunctionDef; lines 14 to 20. boss fidelity
- [test_same_world_biomes](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:22) - FunctionDef; lines 22 to 30. same world biomes
- [test_runner_contract](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:32) - FunctionDef; lines 32 to 36. runner contract
- [test_schema_guards](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:38) - FunctionDef; lines 38 to 40. schema guards
- [test_original_genres_smoke](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:42) - FunctionDef; lines 42 to 45. original genres smoke
- [test_semantic_model_routes_without_runner_keywords](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:47) - FunctionDef; lines 47 to 58. semantic model routes without runner keywords
- [test_semantic_model_routes_without_runner_keywords.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:53) - ClassDef; lines 53 to 56.
- [test_semantic_model_routes_without_runner_keywords.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:54) - FunctionDef; lines 54 to 56.
- [test_semantic_fidelity_rejects_wrong_control_and_missing_exclusion](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:60) - FunctionDef; lines 60 to 66. semantic fidelity rejects wrong control and missing exclusion
- [test_runner_api_and_reverification](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:69) - FunctionDef; lines 69 to 81. runner api and reverification
- [test_boss_and_runner_physics_invariants](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:83) - FunctionDef; lines 83 to 89. boss and runner physics invariants
- [test_primary_control_is_enforced_even_without_enumerated_requirements](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:91) - FunctionDef; lines 91 to 94. primary control is enforced even without enumerated requirements
- [test_supported_biome_normalization_is_backed_by_actual_region_specs](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration7.py:96) - FunctionDef; lines 96 to 99. supported biome normalization is backed by actual region specs

### aether-backend/tests/test_iteration8.py

Regression tests for iteration8. Named test definitions in the companion atlas identify the cases.

Source size: 53 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [test_acceptance_roundtrip](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration8.py:14) - FunctionDef; lines 14 to 20. acceptance roundtrip
- [test_model_tuning_and_intent_survive](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration8.py:22) - FunctionDef; lines 22 to 33. model tuning and intent survive
- [test_model_tuning_and_intent_survive.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration8.py:24) - ClassDef; lines 24 to 27.
- [test_model_tuning_and_intent_survive.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration8.py:25) - FunctionDef; lines 25 to 27.
- [test_profiles_stable_and_validation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration8.py:35) - FunctionDef; lines 35 to 39. profiles stable and validation
- [test_real_api_pipeline](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration8.py:42) - FunctionDef; lines 42 to 53. real api pipeline

### aether-backend/tests/test_iteration9.py

Focused semantic handoff, dependency and generation regressions.

Source size: 173 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [behavior](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:15) - FunctionDef; lines 15 to 19.
- [design](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:22) - FunctionDef; lines 22 to 24.
- [semantic](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:27) - FunctionDef; lines 27 to 31.
- [test_inventory_validation_is_preserved_without_invented_ids](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:34) - FunctionDef; lines 34 to 39. inventory validation is preserved without invented ids
- [test_dependencies](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:47) - FunctionDef; lines 47 to 48. dependencies
- [test_construct_and_fidelity_preserve_temporal_relationships](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:51) - FunctionDef; lines 51 to 59. construct and fidelity preserve temporal relationships
- [test_control_compatibility_rejects_unimplemented_composition](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:62) - FunctionDef; lines 62 to 64. control compatibility rejects unimplemented composition
- [test_live_handoffs_are_semantic_and_bind_numeric_behavior](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:68) - FunctionDef; lines 68 to 87. live handoffs are semantic and bind numeric behavior
- [test_live_handoffs_are_semantic_and_bind_numeric_behavior.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:72) - ClassDef; lines 72 to 82.
- [test_live_handoffs_are_semantic_and_bind_numeric_behavior.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:74) - FunctionDef; lines 74 to 82.
- [test_bounded_repair_keeps_original_prompt_and_inventory_validation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:90) - FunctionDef; lines 90 to 103. bounded repair keeps original prompt and inventory validation
- [test_bounded_repair_keeps_original_prompt_and_inventory_validation.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:93) - ClassDef; lines 93 to 98.
- [test_bounded_repair_keeps_original_prompt_and_inventory_validation.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:95) - FunctionDef; lines 95 to 98.
- [test_shared_switch_gate_constructs_one_door](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:106) - FunctionDef; lines 106 to 117. shared switch gate constructs one door
- [test_semantic_exclusion_does_not_need_literal_no_combat_words](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:119) - FunctionDef; lines 119 to 134. semantic exclusion does not need literal no combat words
- [test_semantic_exclusion_does_not_need_literal_no_combat_words.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:125) - ClassDef; lines 125 to 130.
- [test_semantic_exclusion_does_not_need_literal_no_combat_words.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:127) - FunctionDef; lines 127 to 130.
- [test_multi_role_spawns_and_invalid_concurrency_are_bounded](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:137) - FunctionDef; lines 137 to 139. multi role spawns and invalid concurrency are bounded
- [test_failed_model_repair_is_bounded_and_reports_fields](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:142) - FunctionDef; lines 142 to 153. failed model repair is bounded and reports fields
- [test_failed_model_repair_is_bounded_and_reports_fields.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:145) - ClassDef; lines 145 to 149.
- [test_failed_model_repair_is_bounded_and_reports_fields.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:147) - FunctionDef; lines 147 to 149.
- [test_secondary_designer_labels_do_not_override_semantic_authority](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:156) - FunctionDef; lines 156 to 164. secondary designer labels do not override semantic authority
- [test_secondary_designer_labels_do_not_override_semantic_authority.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:160) - ClassDef; lines 160 to 161.
- [test_secondary_designer_labels_do_not_override_semantic_authority.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:161) - FunctionDef; lines 161 to 161.
- [test_fidelity_does_not_confuse_hostile_projectiles_with_player_weapons](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_iteration9.py:167) - FunctionDef; lines 167 to 173. fidelity does not confuse hostile projectiles with player weapons

### aether-backend/tests/test_jobs.py

Tests for API v1 Endpoints, SQLite Job Store, and Event Store. Conforms to Phase 1 Acceptance Criteria.

Source size: 223 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [setup_test_db](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_jobs.py:18) - FunctionDef; lines 18 to 31. Sets up an isolated SQLite database and artifacts directory for each test.
- [test_job_and_event_store_crud](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_jobs.py:34) - FunctionDef; lines 34 to 65. Verifies SQLite job persistence, event ordering, and updates.
- [test_restart_recovery_marks_non_terminal_jobs](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_jobs.py:68) - FunctionDef; lines 68 to 105. Startup recovery must transition any non-terminal job to FAILED (interrupted by restart).
- [test_api_health_endpoint](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_jobs.py:108) - FunctionDef; lines 108 to 117. Health check returns status, provider, model ID, and boolean key status.
- [test_api_post_game_validation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_jobs.py:120) - FunctionDef; lines 120 to 140. POST /api/v1/games rejects empty prompts and prompts exceeding 1200 characters.
- [test_api_get_game_status_and_not_found](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_jobs.py:143) - FunctionDef; lines 143 to 167. GET /api/v1/games/{id} returns full job state or 404 GAME_NOT_FOUND.
- [test_api_spec_qa_and_events_endpoints](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_jobs.py:170) - FunctionDef; lines 170 to 199. GET /spec, /qa, and /events routes return structured outputs.
- [test_safe_artifact_download](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_jobs.py:202) - FunctionDef; lines 202 to 223. Safe artifact download accepts whitelisted files and blocks path traversal.

### aether-backend/tests/test_mechanic_variety.py

Unit tests for mechanic variety: - New EnemyType enum values: bouncer, patroller, dasher, shooter - ArenaLayout enum values: open, pillars, lanes, maze - ObjectiveType defeat_enemies rules: valid targets 1..30, rejected when attack_mode is avoid_only - VisualOverrides validation: label length limits, hex color validation, shape enums - MockModelProvider keyword routing: flappy/lanes, invaders/shooter, maze/pacman, bounce/pinball, boss/dash - Canonical demo specifications pass GameIR validation

Source size: 363 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [base_spec_json](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:26) - FunctionDef; lines 26 to 29.
- [test_valid_enemy_types_pass](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:37) - FunctionDef; lines 37 to 44. All 5 enemy types must be accepted by the validator.
- [test_invalid_enemy_types_fail](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:48) - FunctionDef; lines 48 to 54. Unapproved enemy types must be rejected by the validator.
- [test_multi_enemy_configs](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:57) - FunctionDef; lines 57 to 67. Up to 2 enemy configurations are allowed per game.
- [test_valid_arena_layouts_pass](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:75) - FunctionDef; lines 75 to 82. All 4 arena layouts must be accepted.
- [test_default_arena_layout_is_open](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:85) - FunctionDef; lines 85 to 92. Omitting arena_layout defaults to 'open'.
- [test_invalid_arena_layout_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:95) - FunctionDef; lines 95 to 101. Unrecognized arena layout must fail validation.
- [test_defeat_enemies_with_attacking_player_passes](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:109) - FunctionDef; lines 109 to 118. defeat_enemies is valid when player can attack (projectile or melee).
- [test_defeat_enemies_with_avoid_only_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:121) - FunctionDef; lines 121 to 128. Semantic check: defeat_enemies must be rejected when player attack_mode is avoid_only.
- [test_defeat_enemies_target_bounds](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:132) - FunctionDef; lines 132 to 139. defeat_enemies target must be between 1 and 30.
- [test_valid_visual_overrides](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:146) - FunctionDef; lines 146 to 163. Valid visual overrides pass validation.
- [test_visual_overrides_label_too_long_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:166) - FunctionDef; lines 166 to 174. Labels exceeding 24 characters must fail validation.
- [test_visual_overrides_invalid_hex_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:178) - FunctionDef; lines 178 to 186. accent_hex must match ^#[0-9a-fA-F]{6}$.
- [test_visual_overrides_invalid_shape_fails](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:190) - FunctionDef; lines 190 to 198. Shape must be one of: circle, square, triangle, diamond.
- [test_visual_overrides_safety_check](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:201) - FunctionDef; lines 201 to 209. Malicious scripts or tags in labels must fail safety regex.
- [test_apply_patch_clamps_defeat_enemies](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:216) - FunctionDef; lines 216 to 229. apply_patch must clamp defeat_enemies target to [1, 30].
- [test_mock_routing_flappy_lanes](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:236) - FunctionDef; lines 236 to 246. 'flappy' / 'lanes' / 'frogger' / 'crossy' routes to lanes layout and patroller.
- [test_mock_routing_invaders_shooter](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:249) - FunctionDef; lines 249 to 259. 'invaders' / 'shooter' routes to pillars layout and shooter enemies.
- [test_mock_routing_maze_pacman](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:262) - FunctionDef; lines 262 to 272. 'maze' / 'pacman' routes to maze layout and coin collector.
- [test_mock_routing_bounce_pinball](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:275) - FunctionDef; lines 275 to 285. 'bounce' / 'pinball' routes to pillars layout and bouncer enemies.
- [test_mock_routing_boss_dash](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:288) - FunctionDef; lines 288 to 298. 'boss' / 'dash' routes to dasher enemies with defeat_enemies objective.
- [test_mock_unsupported_mechanics_limitations](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:301) - FunctionDef; lines 301 to 309. Unsupported requests (3D, multiplayer, gravity platformer) add honest limitations.
- [test_all_canonical_demo_specs_pass_validation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:323) - FunctionDef; lines 323 to 330. Every registered canonical demo route spec must pass validate_game_ir.
- [test_qa_runner_defeat_enemies_win_dispatch](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:337) - FunctionDef; lines 337 to 362. Check 8 in qa_runner dispatches simulatePickup() for defeat_enemies and validates won state.
- [test_qa_runner_defeat_enemies_win_dispatch.MockPage](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:341) - ClassDef; lines 341 to 346.
- [test_qa_runner_defeat_enemies_win_dispatch.MockPage.evaluate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_mechanic_variety.py:342) - FunctionDef; lines 342 to 346.

### aether-backend/tests/test_openai_compat.py

Unit and integration tests for OpenAICompatProvider quota handling and model request counting. Conforms to PART 1 requirements: - HTTP 429 quota-exhausted or daily limits: zero retries, immediate MODEL_HTTP_ERROR. - HTTP 429 with no retry hint: zero retries, immediate MODEL_HTTP_ERROR. - HTTP 429 per-minute rate limit: retried at most once after advised delay (capped at 65s). - Per-process model request counter tracks all model requests and retries accurately.

Source size: 453 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [_make_valid_response_json](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:24) - FunctionDef; lines 24 to 49.
- [FakeResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:52) - ClassDef; lines 52 to 60.
- [FakeResponse.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:53) - FunctionDef; lines 53 to 57.
- [FakeResponse.json](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:59) - FunctionDef; lines 59 to 60.
- [test_429_quota_exhausted_raises_immediately_without_retry](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:63) - FunctionDef; lines 63 to 90. HTTP 429 with quota exhausted indicators must NOT retry and raise MODEL_HTTP_ERROR immediately.
- [test_429_quota_exhausted_raises_immediately_without_retry.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:71) - FunctionDef; lines 71 to 78.
- [test_429_daily_limit_raises_immediately_without_retry](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:93) - FunctionDef; lines 93 to 119. HTTP 429 indicating a daily limit must NOT retry and raise MODEL_HTTP_ERROR immediately.
- [test_429_daily_limit_raises_immediately_without_retry.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:101) - FunctionDef; lines 101 to 108.
- [test_429_no_retry_hint_raises_immediately_without_retry](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:122) - FunctionDef; lines 122 to 148. HTTP 429 with no retry hint header or text must NOT retry and raise MODEL_HTTP_ERROR immediately.
- [test_429_no_retry_hint_raises_immediately_without_retry.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:130) - FunctionDef; lines 130 to 137.
- [test_429_per_minute_retries_once_with_advised_delay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:151) - FunctionDef; lines 151 to 178. HTTP 429 for per-minute rate limit with Retry-After header retries once after advised delay.
- [test_429_per_minute_retries_once_with_advised_delay.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:159) - FunctionDef; lines 159 to 168.
- [test_429_per_minute_caps_delay_at_65s](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:181) - FunctionDef; lines 181 to 208. HTTP 429 advising a delay >65s (e.g. 120s) caps the retry sleep to 65.0s.
- [test_429_per_minute_caps_delay_at_65s.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:189) - FunctionDef; lines 189 to 198.
- [test_429_per_minute_persisting_raises_after_single_retry](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:211) - FunctionDef; lines 211 to 237. If per-minute 429 persists on retry, provider halts immediately without retrying again.
- [test_429_per_minute_persisting_raises_after_single_retry.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:219) - FunctionDef; lines 219 to 226.
- [test_process_model_request_counter](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:240) - FunctionDef; lines 240 to 249. Verify reset_model_request_count and increment_model_request_count.
- [test_fallback_daily_429_on_model_a_then_success_on_b](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:256) - FunctionDef; lines 256 to 296. Daily 429 on model A immediately triggers fallback to model B and succeeds.
- [test_fallback_daily_429_on_model_a_then_success_on_b.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:265) - FunctionDef; lines 265 to 276.
- [test_fallback_503_retried_once_then_fallback](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:299) - FunctionDef; lines 299 to 336. HTTP 503 is retried once on model A, then triggers fallback to model B and succeeds.
- [test_fallback_503_retried_once_then_fallback.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:310) - FunctionDef; lines 310 to 317.
- [test_empty_content_retried_with_larger_max_tokens_success](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:339) - FunctionDef; lines 339 to 363. Missing or empty content on 200 is retried once with larger max_tokens; succeeds if content returned.
- [test_empty_content_retried_with_larger_max_tokens_success.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:347) - FunctionDef; lines 347 to 353.
- [test_empty_content_persisting_raises_model_output_invalid](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:366) - FunctionDef; lines 366 to 385. If empty content persists after retry with larger max_tokens, raise MODEL_OUTPUT_INVALID (never crash).
- [test_empty_content_persisting_raises_model_output_invalid.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:374) - FunctionDef; lines 374 to 376.
- [test_fallback_all_models_exhausted_raises_model_http_error](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:388) - FunctionDef; lines 388 to 419. When all models in the fallback chain fail, raise MODEL_HTTP_ERROR.
- [test_fallback_all_models_exhausted_raises_model_http_error.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:396) - FunctionDef; lines 396 to 402.
- [test_fallback_disabled_raises_immediately_without_fallback](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:422) - FunctionDef; lines 422 to 452. When fallback is disabled, provider raises immediately on quota 429 without switching.
- [test_fallback_disabled_raises_immediately_without_fallback.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_openai_compat.py:430) - FunctionDef; lines 430 to 436.

### aether-backend/tests/test_orchestrator.py

Tests for Orchestrator State Machine and Worker Execution. Conforms to Phase 1 Acceptance Criteria.

Source size: 258 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [setup_test_env](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_orchestrator.py:26) - FunctionDef; lines 26 to 39. Sets up an isolated SQLite database and artifacts directory for each test.
- [test_orchestrator_happy_path](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_orchestrator.py:43) - AsyncFunctionDef; lines 43 to 72. Full lifecycle walk from QUEUED to READY with mock provider and fake QA.
- [test_orchestrator_provider_timeout](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_orchestrator.py:76) - AsyncFunctionDef; lines 76 to 97. Provider timeout marks job FAILED with MODEL_TIMEOUT.
- [test_orchestrator_model_output_invalid](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_orchestrator.py:101) - AsyncFunctionDef; lines 101 to 118. Unparseable model output marks job FAILED with MODEL_OUTPUT_INVALID.
- [test_orchestrator_spec_unsupported](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_orchestrator.py:124) - AsyncFunctionDef; lines 124 to 136. Invalid GameIR specification schema marks job FAILED with SPEC_UNSUPPORTED.
- [test_orchestrator_qa_crash](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_orchestrator.py:140) - AsyncFunctionDef; lines 140 to 158. QA suite crash or subprocess failure marks job FAILED with QA_CRASHED.
- [test_orchestrator_concurrency_queueing](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_orchestrator.py:162) - AsyncFunctionDef; lines 162 to 181. Multiple submitted jobs wait in QUEUED and execute sequentially under concurrency limit 1. All jobs reach terminal states, no stuck jobs.
- [test_orchestrator_no_stuck_jobs_on_fatal_exception](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_orchestrator.py:185) - AsyncFunctionDef; lines 185 to 196. Any unhandled exception guarantees terminal FAILED status with INTERNAL_ERROR.
- [test_orchestrator_failing_qa_stores_failed_checks_in_report_and_events](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_orchestrator.py:200) - AsyncFunctionDef; lines 200 to 258. Verifies that QA execution capturing output preserves failing check IDs in: 1. qa_report_attempt_N.json artifact file 2. job_store qa_summary ('critical_failed') 3. event_store events table ('TESTING' stage with 'FAILED' result containing failed check IDs)

### aether-backend/tests/test_planner.py

Tests for the AETHER Game Planning Service and Model Providers. Conforms to Sections 5.1, 5.2, and 7.2 of the AETHER Specification.

Source size: 304 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [FakeSequenceProvider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:23) - ClassDef; lines 23 to 41. Helper fake provider returning a sequence of preset response strings.
- [FakeSequenceProvider.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:26) - FunctionDef; lines 26 to 29.
- [FakeSequenceProvider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:31) - FunctionDef; lines 31 to 41.
- [_make_valid_spec_json](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:44) - FunctionDef; lines 44 to 84. Generates a valid JSON string wrapped in {"spec": ..., "limitations": []}.
- [test_valid_first_try](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:87) - FunctionDef; lines 87 to 100. Planner succeeds on first attempt with valid model output.
- [test_invalid_first_then_valid_retry](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:103) - FunctionDef; lines 103 to 116. Planner catches invalid output on attempt 1, retries once, and succeeds on attempt 2.
- [test_two_invalid_tries_fail](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:119) - FunctionDef; lines 119 to 132. Planner returns ok=False and MODEL_OUTPUT_INVALID after two consecutive invalid attempts.
- [test_fenced_json_handled](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:135) - FunctionDef; lines 135 to 147. Planner correctly strips markdown code fences (```json ... ```).
- [test_prompt_validation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:150) - FunctionDef; lines 150 to 169. Empty prompts and prompts exceeding 1200 characters are rejected with PROMPT_INVALID.
- [test_provider_timeout_maps_to_model_timeout](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:172) - FunctionDef; lines 172 to 183. ModelTimeoutError raised by provider is mapped to error_code='MODEL_TIMEOUT' without raising.
- [test_provider_timeout_maps_to_model_timeout.TimeoutProvider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:174) - ClassDef; lines 174 to 176.
- [test_provider_timeout_maps_to_model_timeout.TimeoutProvider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:175) - FunctionDef; lines 175 to 176.
- [test_mock_provider_theme_keywords](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:186) - FunctionDef; lines 186 to 207. MockModelProvider returns valid specs matching keywords: spooky, pirate, robot/sci-fi, cozy.
- [test_openai_compat_retry_on_429_and_503](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:210) - FunctionDef; lines 210 to 251. OpenAICompatProvider retries up to 3 times on 429/503 with backoff intervals [2.0, 4.0, 8.0].
- [test_openai_compat_retry_on_429_and_503.MockResponse](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:220) - ClassDef; lines 220 to 227.
- [test_openai_compat_retry_on_429_and_503.MockResponse.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:221) - FunctionDef; lines 221 to 224.
- [test_openai_compat_retry_on_429_and_503.MockResponse.json](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:226) - FunctionDef; lines 226 to 227.
- [test_openai_compat_retry_on_429_and_503.mock_post](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:229) - FunctionDef; lines 229 to 241.
- [test_fences_with_conversational_text](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:254) - FunctionDef; lines 254 to 271. Planner extracts JSON when surrounded by conversational text before and after markdown fences.
- [test_mock_provider_prompts_evaluation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_planner.py:274) - FunctionDef; lines 274 to 304. Verify mock provider behavior for all 4 benchmark prompts.

### aether-backend/tests/test_platformer.py

Regression tests for platformer. Named test definitions in the companion atlas identify the cases.

Source size: 92 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [test_seeded_route_and_roundtrip](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:9) - FunctionDef; lines 9 to 17. seeded route and roundtrip
- [test_meaningful_prompt_variation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:20) - FunctionDef; lines 20 to 28. meaningful prompt variation
- [test_peaceful_excludes_combat](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:31) - FunctionDef; lines 31 to 33. peaceful excludes combat
- [test_unsupported_and_unreachable](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:36) - FunctionDef; lines 36 to 42. unsupported and unreachable
- [test_live_never_silently_falls_back](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:45) - FunctionDef; lines 45 to 48. live never silently falls back
- [test_live_contract_with_provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:51) - FunctionDef; lines 51 to 62. live contract with provider
- [test_live_contract_with_provider.Provider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:54) - ClassDef; lines 54 to 57.
- [test_live_contract_with_provider.Provider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:55) - FunctionDef; lines 55 to 57.
- [test_schema_rejects_generated_code_and_future_genres](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:65) - FunctionDef; lines 65 to 69. schema rejects generated code and future genres
- [test_requirements_guard_records_corrections](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:72) - FunctionDef; lines 72 to 80. requirements guard records corrections
- [test_seeds_change_composition](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:83) - FunctionDef; lines 83 to 87. seeds change composition
- [test_missing_assets_are_classified](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer.py:90) - FunctionDef; lines 90 to 92. missing assets are classified

### aether-backend/tests/test_platformer_api.py

API lifecycle unit tests use explicit browser stubs; real evidence lives in docs/evidence.

Source size: 108 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [client](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_api.py:9) - FunctionDef; lines 9 to 13.
- [submit](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_api.py:16) - FunctionDef; lines 16 to 19.
- [test_persisted_fixture_and_unavailable_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_api.py:22) - FunctionDef; lines 22 to 35. persisted fixture and unavailable qa
- [test_targeted_route_repair_preserves_failure_evidence](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_api.py:38) - FunctionDef; lines 38 to 52. targeted route repair preserves failure evidence
- [test_runtime_defects_are_not_treated_as_balancing](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_api.py:55) - FunctionDef; lines 55 to 60. runtime defects are not treated as balancing
- [test_reverify_retains_initial_report_and_is_bounded](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_api.py:63) - FunctionDef; lines 63 to 69. reverify retains initial report and is bounded
- [test_campaign_intent_and_spec_survive_api_storage](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_api.py:72) - FunctionDef; lines 72 to 83. campaign intent and spec survive api storage
- [test_browser_repair_updates_level_sections](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_api.py:86) - FunctionDef; lines 86 to 97. browser repair updates level sections
- [test_gameplay_intent_links_and_objectives_persist_through_api](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_api.py:100) - FunctionDef; lines 100 to 108. gameplay intent links and objectives persist through api

### aether-backend/tests/test_platformer_fidelity.py

Regression tests for platformer fidelity. Named test definitions in the companion atlas identify the cases.

Source size: 79 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [build](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_fidelity.py:10) - FunctionDef; lines 10 to 13.
- [test_requested_capabilities_survive_an_incorrect_plan](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_fidelity.py:15) - FunctionDef; lines 15 to 22. requested capabilities survive an incorrect plan
- [test_fidelity_fails_when_supported_feature_disappears](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_fidelity.py:24) - FunctionDef; lines 24 to 29. fidelity fails when supported feature disappears
- [test_verification_requires_real_check_evidence](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_fidelity.py:31) - FunctionDef; lines 31 to 38. verification requires real check evidence
- [test_distinct_enemy_behaviors_and_campaign_geometry](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_fidelity.py:40) - FunctionDef; lines 40 to 48. distinct enemy behaviors and campaign geometry
- [test_seeded_generation_is_traversable_and_reproducible](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_fidelity.py:51) - FunctionDef; lines 51 to 55. seeded generation is traversable and reproducible
- [test_exclusions_do_not_become_positive_requirements](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_fidelity.py:57) - FunctionDef; lines 57 to 60. exclusions do not become positive requirements
- [test_model_enumerated_requests_survive_wording_outside_phrase_rules](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_fidelity.py:62) - FunctionDef; lines 62 to 71. model enumerated requests survive wording outside phrase rules
- [test_configured_timer_survives_into_actual_hazard_components](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_platformer_fidelity.py:73) - FunctionDef; lines 73 to 79. configured timer survives into actual hazard components

### aether-backend/tests/test_regional_dungeon.py

Regression for the user's saved dark/garden dungeon and gated region placement.

Source size: 58 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [design](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_regional_dungeon.py:11) - FunctionDef; lines 11 to 13.
- [reachable](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_regional_dungeon.py:15) - FunctionDef; lines 15 to 23.
- [test_region_gates_keep_prerequisites_outside_and_treasure_inside](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_regional_dungeon.py:26) - FunctionDef; lines 26 to 41. region gates keep prerequisites outside and treasure inside
- [test_actual_themes_do_not_turn_dark_crypt_into_ice](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_regional_dungeon.py:43) - FunctionDef; lines 43 to 44. actual themes do not turn dark crypt into ice
- [test_saved_semantic_capabilities_bind_to_adventure_components](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_regional_dungeon.py:46) - FunctionDef; lines 46 to 51. saved semantic capabilities bind to adventure components
- [test_failed_early_goal_does_not_grant_unreachable_key_or_unlock](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_regional_dungeon.py:53) - FunctionDef; lines 53 to 58. failed early goal does not grant unreachable key or unlock

### aether-backend/tests/test_repair.py

Tests for the bounded parameter-repair service (services/repair.py) and the labeled mock repair responder. Conforms to Phase 4 acceptance criteria: patch validation, bounds, no-op rejection, extra=forbid.

Source size: 447 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [ScriptedProvider](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:53) - ClassDef; lines 53 to 65. Returns pre-scripted replies in order; records the prompts it received.
- [ScriptedProvider.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:58) - FunctionDef; lines 58 to 60.
- [ScriptedProvider.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:62) - FunctionDef; lines 62 to 65.
- [_too_hard](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:68) - FunctionDef; lines 68 to 69.
- [test_too_hard_sample_is_valid_gameir_and_matches_frontend_file](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:75) - FunctionDef; lines 75 to 82. too hard sample is valid gameir and matches frontend file
- [test_system_prompt_lists_allowed_fields_and_forbids_theme_changes](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:88) - FunctionDef; lines 88 to 102. system prompt lists allowed fields and forbids theme changes
- [test_parse_patch_rejects_forbidden_or_unknown_keys](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:106) - FunctionDef; lines 106 to 109. parse patch rejects forbidden or unknown keys
- [test_parse_patch_accepts_fenced_json_and_envelope](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:112) - FunctionDef; lines 112 to 119. parse patch accepts fenced json and envelope
- [test_parse_patch_rejects_non_json_and_wrong_types](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:122) - FunctionDef; lines 122 to 126. parse patch rejects non json and wrong types
- [test_propose_repair_applies_valid_patch_and_computes_diff](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:132) - FunctionDef; lines 132 to 152. propose repair applies valid patch and computes diff
- [test_propose_repair_clamps_out_of_range_values_to_contract_bounds](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:155) - FunctionDef; lines 155 to 173. propose repair clamps out of range values to contract bounds
- [test_noop_patch_rejected_then_one_retry_succeeds](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:176) - FunctionDef; lines 176 to 187. noop patch rejected then one retry succeeds
- [test_noop_patch_twice_fails_without_exception](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:190) - FunctionDef; lines 190 to 199. noop patch twice fails without exception
- [test_theme_change_attempt_is_rejected_both_times](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:202) - FunctionDef; lines 202 to 206. theme change attempt is rejected both times
- [test_provider_errors_are_returned_not_raised](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:209) - FunctionDef; lines 209 to 223. provider errors are returned not raised
- [test_provider_errors_are_returned_not_raised.Boom](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:210) - ClassDef; lines 210 to 217.
- [test_provider_errors_are_returned_not_raised.Boom.__init__](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:213) - FunctionDef; lines 213 to 214.
- [test_provider_errors_are_returned_not_raised.Boom.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:216) - FunctionDef; lines 216 to 217.
- [test_compute_spec_diff_only_lists_changed_fields](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:226) - FunctionDef; lines 226 to 232. compute spec diff only lists changed fields
- [test_mock_planner_repair_demo_prompt_returns_too_hard_spec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:238) - FunctionDef; lines 238 to 243. mock planner repair demo prompt returns too hard spec
- [test_mock_repair_responder_is_deterministic_labeled_and_effective](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:246) - FunctionDef; lines 246 to 259. mock repair responder is deterministic labeled and effective
- [test_mock_repair_never_returns_noop_on_repeated_repairs](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:262) - FunctionDef; lines 262 to 273. mock repair never returns noop on repeated repairs
- [test_flee_vector_runs_away_from_nearest_enemy](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:279) - FunctionDef; lines 279 to 282. flee vector runs away from nearest enemy
- [test_flee_vector_pushes_away_from_walls_toward_centre](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:285) - FunctionDef; lines 285 to 289. flee vector pushes away from walls toward centre
- [repair_env](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:302) - FunctionDef; lines 302 to 311.
- [_qa_report_sample](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:314) - FunctionDef; lines 314 to 327.
- [test_state_machine_fail_fail_pass_reaches_ready](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:331) - AsyncFunctionDef; lines 331 to 365. Fail (attempt 1) -> Repair -> Fail (attempt 2) -> Repair -> Pass (attempt 3) -> READY.
- [test_state_machine_fail_fail_pass_reaches_ready.mock_execute_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:342) - AsyncFunctionDef; lines 342 to 343.
- [test_state_machine_fail_x3_ends_failed_repair_limit_reached](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:369) - AsyncFunctionDef; lines 369 to 389. Fail x3 reaches bounded repair limit (2 repairs max) and ends FAILED with REPAIR_LIMIT_REACHED.
- [test_state_machine_fail_x3_ends_failed_repair_limit_reached.mock_execute_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:376) - AsyncFunctionDef; lines 376 to 377.
- [test_state_machine_non_patchable_skips_repair](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:393) - AsyncFunctionDef; lines 393 to 419. A non-patchable check failure (runtime bug) does not trigger repair; logs needs developer and fails.
- [test_state_machine_non_patchable_skips_repair.mock_execute_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:400) - AsyncFunctionDef; lines 400 to 401.
- [test_state_machine_qa_crashed_when_runner_crashes](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:423) - AsyncFunctionDef; lines 423 to 445. QA suite timeout or subprocess crash ends FAILED with QA_CRASHED and no repair.
- [test_state_machine_qa_crashed_when_runner_crashes.mock_crashing_qa](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_repair.py:430) - AsyncFunctionDef; lines 430 to 431.

### aether-backend/tests/test_slow_player.py

Unit test for slow player wall-approach time scaling and repair trigger eligibility. Verifies that: 1. Dynamic wall approach step calculation provides enough time for schema min speed (100 px/s). 2. A QA report where movement_speed_consistent passes and only patchable survival checks fail correctly marks repair_recommended = True.

Source size: 51 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [test_wall_approach_scaling](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_slow_player.py:12) - FunctionDef; lines 12 to 26. Verify that slow player speeds (100 px/s, 110 px/s) scale approach duration >= 7.5s.
- [test_wall_approach_scaling.calc_steps](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_slow_player.py:14) - FunctionDef; lines 14 to 17.
- [test_p06_failure_profile_triggers_repair](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/tests/test_slow_player.py:29) - FunctionDef; lines 29 to 51. When movement_speed_consistent passes and only idle/flee fail, repair is recommended.

### aether-frontend/tests/adventure-state.test.mjs

Regression tests for adventure-state.test. Named test definitions in the companion atlas identify the cases.

Source size: 49 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [fixture](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/tests/adventure-state.test.mjs:5) - function variable; lines 5 to 5.

Test cases:

- early pickups persist, delivery consumes quantities once and dialogue reflects completion
- delivery requires full inventory and a second talk; restart creates fresh state
- dungeon gates require both a real key and switch, preserve state through area transition
- exploration is event-driven and unvisited landmarks do not complete
- multi-item delivery consumes the whole requested set atomically

### aether-frontend/tests/iteration10.test.mjs

Regression tests for iteration10.test. Named test definitions in the companion atlas identify the cases.

Source size: 30 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [load](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/tests/iteration10.test.mjs:21) - function variable; lines 21 to 21.
- [measure](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/tests/iteration10.test.mjs:22) - function variable; lines 22 to 27.

Test cases:

- three configured boss attacks have distinct windups, outputs and one-shot slam emission
- easy and extreme courses differ in actual speed, obstacle width and reaction time

### aether-frontend/tests/iteration7.test.mjs

Regression tests for iteration7.test. Named test definitions in the companion atlas identify the cases.

Source size: 25 lines including whitespace/comments. This is not an authorship or effort metric.

Test cases:

- seeded generation continues with bounded state and reaction margins
- ground jump is grounded-only and clears each generated obstacle at supported speeds
- flap airborne impulse, obstacle score once, death and deterministic restart
- finite finish and speed curve
- boss telegraphs alternating charge and volley and accelerates phase two
- nested biome priority and explicitly local slipperiness

### aether-frontend/tests/iteration8.test.mjs

Regression tests for iteration8.test. Named test definitions in the companion atlas identify the cases.

Source size: 60 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [spec](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/tests/iteration8.test.mjs:7) - function variable; lines 7 to 7.
- [course](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/tests/iteration8.test.mjs:9) - function; lines 9 to 9.

Test cases:

- contrasting specifications produce different measurable geometry and motifs
- seeded phrases vary geometry and composition, restart is deterministic, active state stays bounded
- ground phrases admit a real grounded-jump trajectory at both speed extremes
- flying beam rejects impossible corridors and retains witnesses across seeded phrases
- physics bounds, finite finish, stable progression, scoring, collision and session best
- themes select coherent distinct existing atlas roles and compositions

### aether-frontend/tests/iteration9.test.mjs

Regression tests for iteration9.test. Named test definitions in the companion atlas identify the cases.

Source size: 40 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [config](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/tests/iteration9.test.mjs:5) - function variable; lines 5 to 5.

Test cases:

- spawn safety, bounded state, seed determinism and no spawn debt
- spawn candidates have full body clearance and stay in reachable component
- shared gate stays closed after first switch, opens exactly once after both
- mixed archetypes always choose one registered role across many seeds

### aether-frontend/tests/platformer-behaviors.test.mjs

Regression tests for platformer-behaviors.test. Named test definitions in the companion atlas identify the cases.

Source size: 140 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [decide](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-frontend/tests/platformer-behaviors.test.mjs:20) - function variable; lines 20 to 20.

Test cases:

- proximity icicle warns before falling and only resets after collision cooldown
- timer icicle triggers without a nearby player at its configured period
- patrol reverses at boundaries; chase reacts to player; shooter holds position and fires in lane
- structured exit animation distinguishes flashing from glowing and disabled indicators
- exit collection gate precedes transition; only last level completes campaign
- level settings preserve false and old saved levels inherit omitted or null settings
- registered trigger conditions distinguish interaction, pressure, proximity and projectile events
- all/any links latch once, deduplicate events and preserve campaign progress without sharing mutable state
- objective conjunction tracks specific defeats, collections, switches, survival and deadline failure
- platform motion remains bounded on the configured axis over repeated cycles
- ranged windup fires once, cooldown gates attacks, turret anchors, and ambusher commits a bounded lunge
- shooters reposition before firing while turrets hold their position

## Development and verification scripts

### aether-backend/scripts/api_walk.py

Legacy v1 API acceptance walkthrough with deliberately fake QA/provider support for lifecycle testing, not real-play evidence.

Source size: 286 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/api_walk.py:29) - FunctionDef; lines 29 to 282.

### aether-backend/scripts/check_movement.py

Movement and wall-sliding consistency probe/wrapper for the older arena runtime.

Source size: 125 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [is_server_listening](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/check_movement.py:37) - FunctionDef; lines 37 to 42.
- [ensure_dev_server](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/check_movement.py:45) - FunctionDef; lines 45 to 64.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/check_movement.py:71) - FunctionDef; lines 71 to 121.

### aether-backend/scripts/e2e_smoke.py

Legacy v1 server/submission/poll/spec/browser integration driver. Inspect provider mode and port ownership before execution.

Source size: 386 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [is_http_ready](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/e2e_smoke.py:40) - FunctionDef; lines 40 to 46.
- [start_backend](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/e2e_smoke.py:49) - FunctionDef; lines 49 to 78.
- [start_frontend](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/e2e_smoke.py:81) - FunctionDef; lines 81 to 97.
- [wait_for_services](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/e2e_smoke.py:100) - FunctionDef; lines 100 to 123.
- [stop_process](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/e2e_smoke.py:126) - FunctionDef; lines 126 to 134.
- [run_e2e](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/e2e_smoke.py:137) - FunctionDef; lines 137 to 372.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/e2e_smoke.py:375) - FunctionDef; lines 375 to 382.

### aether-backend/scripts/run_planner_bench.py

Planner benchmark entry point; root version delegates to the backend implementation. Real-provider mode can consume requests.

Source size: 391 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [find_prompts_file](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/run_planner_bench.py:45) - FunctionDef; lines 45 to 54.
- [run_benchmark](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/run_planner_bench.py:57) - FunctionDef; lines 57 to 337.
- [generate_markdown_report](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/run_planner_bench.py:340) - FunctionDef; lines 340 to 379.

### aether-backend/scripts/run_qa_all.py

Browser QA across built-in legacy arena demo routes.

Source size: 18 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-backend/scripts/run_qa_fixtures.py

Intentionally broken legacy runtime fixtures that should fail selected QA checks.

Source size: 18 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-backend/scripts/try_planner.py

Planner command-line probe; root version delegates to backend implementation. Inspect provider before running.

Source size: 162 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [evaluate_output](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/try_planner.py:36) - FunctionDef; lines 36 to 90. Evaluates whether the output matches the prompt and limitations are honest.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/try_planner.py:93) - FunctionDef; lines 93 to 158.

### aether-backend/scripts/ui_smoke.py

Older UI smoke-test entry point; root version delegates to backend driver. Selectors may reflect its original UI generation.

Source size: 204 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [find_frontend_dir](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/ui_smoke.py:20) - FunctionDef; lines 20 to 30.
- [is_server_ready](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/ui_smoke.py:38) - FunctionDef; lines 38 to 44.
- [ensure_frontend_server](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/ui_smoke.py:47) - FunctionDef; lines 47 to 76. Starts Vite dev server if not already running.
- [run_tests](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-backend/scripts/ui_smoke.py:79) - FunctionDef; lines 79 to 200.

### scripts/aggregate_eval_results.py

Aggregates saved legacy evaluation JSON into a chronological report. Does not establish current multi-genre success.

Source size: 249 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [load_eval_artifacts](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/aggregate_eval_results.py:18) - FunctionDef; lines 18 to 34.
- [generate_markdown](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/aggregate_eval_results.py:37) - FunctionDef; lines 37 to 236.
- [aggregate](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/aggregate_eval_results.py:239) - FunctionDef; lines 239 to 245.

### scripts/api_walk.py

Legacy v1 API acceptance walkthrough with deliberately fake QA/provider support for lifecycle testing, not real-play evidence.

Source size: 290 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/api_walk.py:33) - FunctionDef; lines 33 to 286.

### scripts/build_adventure_catalog.py

Curates registered source artwork into terrain/animation/role metadata and validates resources; downloaded demo code is not the runtime.

Source size: 188 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [sha](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/build_adventure_catalog.py:23) - FunctionDef; lines 23 to 23.
- [pack](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/build_adventure_catalog.py:26) - FunctionDef; lines 26 to 33.
- [asset](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/build_adventure_catalog.py:36) - FunctionDef; lines 36 to 51.
- [crop](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/build_adventure_catalog.py:54) - FunctionDef; lines 54 to 58.
- [compose](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/build_adventure_catalog.py:61) - FunctionDef; lines 61 to 62.
- [old_animations](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/build_adventure_catalog.py:65) - FunctionDef; lines 65 to 68.
- [ninja](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/build_adventure_catalog.py:71) - FunctionDef; lines 71 to 124.
- [tiny_actor](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/build_adventure_catalog.py:127) - FunctionDef; lines 127 to 139.
- [tiny](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/build_adventure_catalog.py:142) - FunctionDef; lines 142 to 182.

### scripts/capture_theme_screenshots.py

Captures older arena theme demo screenshots and a visual contact sheet.

Source size: 203 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [is_server_listening](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/capture_theme_screenshots.py:60) - FunctionDef; lines 60 to 65.
- [ensure_vite_server](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/capture_theme_screenshots.py:68) - FunctionDef; lines 68 to 100.
- [capture_screenshots](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/capture_theme_screenshots.py:103) - FunctionDef; lines 103 to 147.
- [build_contact_sheet](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/capture_theme_screenshots.py:150) - FunctionDef; lines 150 to 193.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/capture_theme_screenshots.py:196) - FunctionDef; lines 196 to 199.

### scripts/check_iteration10.py

Replays captured production decisions through real family browser adapters without new provider inference.

Source size: 65 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [save](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/check_iteration10.py:17) - FunctionDef; lines 17 to 17.
- [prepare](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/check_iteration10.py:19) - FunctionDef; lines 19 to 40.
- [prepare.Replay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/check_iteration10.py:22) - ClassDef; lines 22 to 27.
- [prepare.Replay.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/check_iteration10.py:24) - FunctionDef; lines 24 to 27.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/check_iteration10.py:42) - FunctionDef; lines 42 to 63.

### scripts/check_iteration2_generation_flow.py

Creator submission and configured timer regression driver. Does not substitute client-side progress for backend events.

Source size: 55 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/check_iteration5_ui.py

Creator integration probe using an explicit offline submission.

Source size: 58 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/check_iteration7.py

Focused multi-family browser acceptance using saved/fixture inputs rather than new model inference.

Source size: 22 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/check_iteration7_api.py

Persisted API integration driver with fixture/live options. Live work includes current semantic and design boundaries.

Source size: 18 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/check_iteration7_creator.py

Creator submission, Inspector, controls and mobile tap probes in explicit offline mode.

Source size: 29 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [record](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/check_iteration7_creator.py:9) - FunctionDef; lines 9 to 9.

### scripts/check_iteration8.py

Fixture-backed runner Chromium and real-key control checks, separate from controlled-state functional probes.

Source size: 38 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/check_iteration9.py

Focused typed gameplay composition acceptance driver and runtime evidence collection.

Source size: 11 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/check_movement.py

Movement and wall-sliding consistency probe/wrapper for the older arena runtime.

Source size: 15 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/check_studio_ui.py

Active creator UI checks; can inspect a saved job, restart and JSON artifact export.

Source size: 84 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/check_studio_ui.py:8) - FunctionDef; lines 8 to 81.

### scripts/demo_check.py

Checks provider configuration, backend/frontend and saved fallbacks. Optional ping can issue a real provider request.

Source size: 244 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [check_api_key_configuration](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/demo_check.py:30) - FunctionDef; lines 30 to 72. Verifies that API key is set without printing secret characters.
- [check_backend_health](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/demo_check.py:75) - FunctionDef; lines 75 to 92. Checks FastAPI backend health endpoint.
- [check_frontend_status](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/demo_check.py:95) - FunctionDef; lines 95 to 116. Checks if frontend dev server is running or dist assets exist.
- [check_offline_fallbacks](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/demo_check.py:119) - FunctionDef; lines 119 to 182. Verifies that all 3 offline fallback demos exist and conform to GameIR.
- [execute_optional_ping](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/demo_check.py:185) - FunctionDef; lines 185 to 202. Sends exactly 1 lightweight model completion request to measure latency.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/demo_check.py:205) - FunctionDef; lines 205 to 240.

### scripts/e2e_smoke.py

Legacy v1 server/submission/poll/spec/browser integration driver. Inspect provider mode and port ownership before execution.

Source size: 423 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [is_http_ready](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/e2e_smoke.py:44) - FunctionDef; lines 44 to 50.
- [start_backend](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/e2e_smoke.py:53) - FunctionDef; lines 53 to 82.
- [start_frontend](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/e2e_smoke.py:85) - FunctionDef; lines 85 to 100.
- [wait_for_services](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/e2e_smoke.py:103) - FunctionDef; lines 103 to 126.
- [stop_process](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/e2e_smoke.py:129) - FunctionDef; lines 129 to 137.
- [run_e2e](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/e2e_smoke.py:140) - FunctionDef; lines 140 to 409.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/e2e_smoke.py:412) - FunctionDef; lines 412 to 419.

### scripts/evaluate_iteration2.py

Historical persisted-API acceptance evaluation for selected prompts. Inspect mode and current interpretation/designer call count.

Source size: 45 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/evaluate_platformers.py

Submits persisted platformer evaluations, keeping fixture/live modes and verification distinct. Live mode consumes provider requests.

Source size: 57 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/evaluate_platformers.py:14) - FunctionDef; lines 14 to 54.

### scripts/live_iteration10.py

Runs current live cases under a shared budget or replays captured decisions with --replay; provenance categories must stay distinct.

Source size: 45 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/live_iteration10.py:14) - FunctionDef; lines 14 to 43.

### scripts/live_iteration9.py

Explicit live semantic/designer verification of selected cases with bounded corrections. Consumes provider requests.

Source size: 47 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [save](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/live_iteration9.py:12) - FunctionDef; lines 12 to 12.

### scripts/make_fallback.py

Packages selected saved arena evaluation specs/reports/events into public offline demo resources.

Source size: 292 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [DemoConfig](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/make_fallback.py:29) - ClassDef; lines 29 to 42.
- [fetch_events_for_game](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/make_fallback.py:91) - FunctionDef; lines 91 to 116.
- [fetch_game_row](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/make_fallback.py:119) - FunctionDef; lines 119 to 139.
- [make_fallbacks](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/make_fallback.py:142) - FunctionDef; lines 142 to 288.

### scripts/platformer_fixtures.py

Rebuilds explicit deterministic platformer fixture JSON. This changes sample files rather than calling a model.

Source size: 26 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/play_iteration10.py

Real-time survival and runner trajectory checks. Adventure evasion uses disclosed teleports; runner trajectories use real keyboard controls.

Source size: 50 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/prepare_iteration8.py

Creates deterministic runner acceptance configurations for local verification.

Source size: 22 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [prepare](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/prepare_iteration8.py:13) - FunctionDef; lines 13 to 21.

### scripts/rebuild_adventure_job.py

Reconstructs a saved adventure design with current builder code, preserving provenance rather than asking the model again.

Source size: 34 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [saved_plan](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/rebuild_adventure_job.py:19) - FunctionDef; lines 19 to 21.

### scripts/rebuild_iteration2.py

Developer rebuild of saved platformer designs and evidence; not an automatic repair agent result.

Source size: 56 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/rebuild_iteration5.py

Developer rebuild of saved adventure designs using the configured local database/artifact root.

Source size: 44 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/rebuild_iteration6.py

Developer rebuild of saved adventure designs followed by explicit browser retests.

Source size: 61 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/repair_demo.py

Legacy numeric-repair demonstration with selectable offline/real-provider behavior and recorded diffs.

Source size: 400 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [is_http_ready](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/repair_demo.py:58) - FunctionDef; lines 58 to 64.
- [start_backend](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/repair_demo.py:67) - FunctionDef; lines 67 to 94.
- [start_frontend](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/repair_demo.py:97) - FunctionDef; lines 97 to 113.
- [wait_for_services](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/repair_demo.py:116) - FunctionDef; lines 116 to 139.
- [stop_process](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/repair_demo.py:142) - FunctionDef; lines 142 to 150.
- [print_qa_report_summary](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/repair_demo.py:153) - FunctionDef; lines 153 to 176.
- [print_diff_table](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/repair_demo.py:179) - FunctionDef; lines 179 to 193.
- [run_repair_demo](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/repair_demo.py:196) - FunctionDef; lines 196 to 387.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/repair_demo.py:390) - FunctionDef; lines 390 to 396.

### scripts/replay_iteration9_api.py

Injects captured model decisions into the actual persisted API/browser lifecycle, with no fresh provider inference.

Source size: 28 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [CapturedGeminiReplay](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/replay_iteration9_api.py:14) - ClassDef; lines 14 to 19.
- [CapturedGeminiReplay.complete](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/replay_iteration9_api.py:16) - FunctionDef; lines 16 to 19.

### scripts/resume_iteration10.py

Recovers saved interpretation/design decisions after a developer fix and may use a fresh design completion.

Source size: 38 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/retest_iteration7_live.py

Re-verifies a previously saved live design after explicit developer normalization; not a clean fresh generation.

Source size: 15 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/run_eval.py

Older arena full-pipeline benchmark runner, budget accounting, QA/evaluation records and result export.

Source size: 1057 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [find_prompts_file](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:61) - FunctionDef; lines 61 to 71. Finds a prompt JSON file in the canonical aether-backend/bench directory.
- [load_eval_prompts](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:74) - FunctionDef; lines 74 to 127. Loads standard prompts and stress prompts from the canonical benchmark location, optionally injecting a custom prompt and filtering by prompt IDs.
- [classify_qa_failure](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:130) - FunctionDef; lines 130 to 147. Classifies a QA failure into one of the standardized categories: schema, rendering, interaction, objective, restart, timeout, provider_error, not_run.
- [is_server_listening](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:150) - FunctionDef; lines 150 to 155. Checks if a local TCP port has an active listener.
- [ensure_servers_if_needed](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:158) - FunctionDef; lines 158 to 203. If real QA is required and servers are not running, starts them.
- [stop_servers](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:206) - FunctionDef; lines 206 to 218. Terminates dev servers started by the harness.
- [run_evaluation](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:221) - FunctionDef; lines 221 to 683. Executes the full evaluation pipeline per rules 1-6.
- [run_evaluation.write_disk_artifacts](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:338) - FunctionDef; lines 338 to 359. Writes .json, .md, and EVAL_RESULTS.md to disk immediately.
- [compute_eval_summary](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:686) - FunctionDef; lines 686 to 801. Computes headline metrics, per-model breakdowns, and summary dictionary.
- [print_cli_summary](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:804) - FunctionDef; lines 804 to 842. Prints the evaluation results summary table to stdout.
- [generate_markdown_report](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:845) - FunctionDef; lines 845 to 921. Generates detailed markdown content for eval artifact.
- [generate_docs_eval_results](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:924) - FunctionDef; lines 924 to 1016. Generates the content for docs/EVAL_RESULTS.md.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_eval.py:1019) - FunctionDef; lines 1019 to 1053.

### scripts/run_planner_bench.py

Planner benchmark entry point; root version delegates to the backend implementation. Real-provider mode can consume requests.

Source size: 15 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/run_qa_all.py

Browser QA across built-in legacy arena demo routes.

Source size: 227 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [QAResult](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_qa_all.py:24) - ClassDef; lines 24 to 34.
- [is_server_listening](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_qa_all.py:83) - FunctionDef; lines 83 to 89. Checks if a TCP port is currently accepting connections.
- [ensure_dev_server](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_qa_all.py:92) - FunctionDef; lines 92 to 130. Ensures Vite dev server is running on http://localhost:5173.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_qa_all.py:133) - FunctionDef; lines 133 to 223.

### scripts/run_qa_fixtures.py

Intentionally broken legacy runtime fixtures that should fail selected QA checks.

Source size: 204 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [FixtureDef](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_qa_fixtures.py:40) - ClassDef; lines 40 to 44.
- [is_server_listening](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_qa_fixtures.py:69) - FunctionDef; lines 69 to 74.
- [ensure_dev_server](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_qa_fixtures.py:77) - FunctionDef; lines 77 to 109.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_qa_fixtures.py:112) - FunctionDef; lines 112 to 200.

### scripts/run_real_eval.ps1

PowerShell entry point for configured real-model arena evaluation; this can consume provider requests.

Source size: 174 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Stop](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_real_eval.ps1:79) - JS symbol; lines 79 to 79.

### scripts/run_variety_qa.py

Runs browser probes over older arena enemy/layout variety demos and can produce a contact sheet.

Source size: 245 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [is_server_listening](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_variety_qa.py:37) - FunctionDef; lines 37 to 42.
- [ensure_dev_server](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_variety_qa.py:44) - FunctionDef; lines 44 to 80.
- [make_contact_sheet](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_variety_qa.py:127) - FunctionDef; lines 127 to 173. Generates a composite contact sheet image from screenshots.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/run_variety_qa.py:176) - FunctionDef; lines 176 to 241.

### scripts/start_all.ps1

Local launcher for backend/frontend, provider health check and Studio browser. -Mock opens explicit fixture mode.

Source size: 106 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/stop_all.ps1

Local server teardown utility. Review selected ports/processes before use on a shared machine.

Source size: 42 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/trace_iteration2.py

Records actual parser/planner/construction contracts for diagnosis, with explicit provider provenance.

Source size: 36 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/try_planner.py

Planner command-line probe; root version delegates to backend implementation. Inspect provider before running.

Source size: 15 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/ui_smoke.py

Older UI smoke-test entry point; root version delegates to backend driver. Selectors may reflect its original UI generation.

Source size: 18 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/upgrade_adventure_art.py

Developer-applied art upgrade for saved adventure jobs while preserving original design/geometry evidence; requires runtime re-verification.

Source size: 40 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/verify_iteration3.py

Platformer/campaign runtime acceptance driver; optional live mode consumes provider work, fixture probes use controlled positions.

Source size: 69 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_iteration3.py:22) - FunctionDef; lines 22 to 65.
- [main.save](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_iteration3.py:34) - FunctionDef; lines 34 to 35.

### scripts/verify_iteration4.py

Focused mechanic/campaign acceptance with deterministic and optional live cases.

Source size: 87 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [mixed_design](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_iteration4.py:25) - FunctionDef; lines 25 to 43.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_iteration4.py:46) - FunctionDef; lines 46 to 84.

### scripts/verify_iteration5.py

Adventure acceptance submissions through the API with fixture/live selection. Older call-count comments can predate semantic interpretation.

Source size: 37 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [request](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_iteration5.py:14) - FunctionDef; lines 14 to 17.

### scripts/verify_iteration6.py

Adventure world/runtime acceptance, with explicit deterministic and optional live paths.

Source size: 58 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [request](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_iteration6.py:19) - FunctionDef; lines 19 to 21.

### scripts/verify_iteration9_examples.py

Runs representative offline examples through the existing genre-specific browser QA adapters.

Source size: 20 lines including whitespace/comments. This is not an authorship or effort metric.

### scripts/verify_pipeline_e2e.py

Historical Forge UI end-to-end repair driver. Its selectors and /forge assumptions need checking against the active Studio interception.

Source size: 231 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [get_game_record](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_pipeline_e2e.py:35) - FunctionDef; lines 35 to 50. Reads game record directly from SQLite app.db games table.
- [get_qa_artifact](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_pipeline_e2e.py:53) - FunctionDef; lines 53 to 71. Reads the exact qa_report_attempt_N.json artifact from disk.
- [run_single_flow](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_pipeline_e2e.py:74) - FunctionDef; lines 74 to 185.
- [run_single_flow.on_response](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_pipeline_e2e.py:87) - FunctionDef; lines 87 to 95.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_pipeline_e2e.py:188) - FunctionDef; lines 188 to 227.

### scripts/verify_slow_player_qa.py

Legacy arena regression for minimum-speed wall reach and whether failure classification permits numeric repair.

Source size: 111 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [is_listening](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_slow_player_qa.py:29) - FunctionDef; lines 29 to 34.
- [ensure_vite](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_slow_player_qa.py:37) - FunctionDef; lines 37 to 57.
- [main](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/scripts/verify_slow_player_qa.py:60) - FunctionDef; lines 60 to 107.

## Unused Next starter

### aether-web/eslint.config.mjs

Unused starter lint configuration.

Source size: 18 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-web/next.config.ts

Unused starter Next configuration.

Source size: 7 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-web/postcss.config.mjs

Unused starter CSS pipeline configuration.

Source size: 7 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-web/src/app/globals.css

Unused starter global styling.

Source size: 26 lines including whitespace/comments. This is not an authorship or effort metric.

### aether-web/src/app/layout.tsx

Unused Next.js starter root layout and metadata.

Source size: 33 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [RootLayout](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-web/src/app/layout.tsx:20) - function; lines 20 to 33.

### aether-web/src/app/page.tsx

Unused Next.js starter home page, separate from the active Vite product.

Source size: 65 lines including whitespace/comments. This is not an authorship or effort metric.

Named definitions and locations:

- [Home](C:/Users/ayaan/Downloads/aether-fyp-60-main/aether-fyp-60-main/aether-web/src/app/page.tsx:3) - function; lines 3 to 65.

## Configuration and noncode files

- README.md: current orientation and launch commands, with some historical counts; current source/tests take priority.
- .gitignore: ignore rules; already tracked files remain tracked. The backend .env is tracked in this snapshot; do not display its contents in the defense.
- aether-backend/requirements.txt: backend declared dependencies; compare imports against a clean install before claiming environment reproducibility.
- aether-backend/.env.example: provider/frontend/database variable examples, not a guarantee that each named service is active.
- aether-backend/.env: local provider and other configuration. Values intentionally excluded.
- aether-backend/pytest.ini: pytest import path/test discovery settings.
- pyrefly.toml and aether-backend/pyrefly.toml: Python static-analysis configuration.
- aether-backend/bench/prompts.json and stress_prompts.json: curated legacy benchmark inputs.
- aether-frontend/package.json and package-lock.json: scripts/dependency constraints and resolved lock; not game blueprints.
- aether-frontend/index.html: SPA root HTML loaded by Vite.
- aether-frontend/tsconfig.json, tsconfig.app.json, tsconfig.node.json: TypeScript project references and browser/build-tool compiler settings.
- aether-frontend/.env.example: frontend configuration examples. Current Studio uses relative /api paths and Vite proxy; legacy clients use VITE_API_URL.
- aether-frontend/README.md: frontend setup notes; inspect source for the active route behavior.
- aether-web/package.json, lockfile, tsconfig.json, README.md, AGENTS.md and CLAUDE.md: separate starter project setup/instructions, not the active product engine.
- aether-frontend/src/assets and aether-web/public: starter/landing/static images; identify actual imports before describing a displayed asset.
- Mock Games/*.html: standalone historical mock games. They are not the current v2 generation backend or assembled GameIR runtime.

## Fixtures assets and generated data

public/fixtures/*.json are saved concrete v2 specs loaded by Studio sample buttons. Each has an explicit family/schema and selected art; they are not fresh model responses.

- aether-frontend/public/fixtures/auto-runner.json: Neon Overdrive - runner, schema 2.2, seed 7.
- aether-frontend/public/fixtures/crypt.json: The Forgotten Crypt - adventure, schema 2.1, seed 42.
- aether-frontend/public/fixtures/dungeon.json: The Sealed Depths - adventure, schema 2.1, seed 42.
- aether-frontend/public/fixtures/flap.json: Cloudwing - runner, schema 2.2, seed 7.
- aether-frontend/public/fixtures/forest.json: The Verdant Passage - platformer, schema 2.0, seed 726278652.
- aether-frontend/public/fixtures/ice.json: The Frostbound Vault - platformer, schema 2.0, seed 3064581167.
- aether-frontend/public/fixtures/industrial.json: The Copperworks - platformer, schema 2.0, seed 3775277847.
- aether-frontend/public/fixtures/peaceful.json: The Verdant Passage - platformer, schema 2.0, seed 3791054245.
- aether-frontend/public/fixtures/rpg-forest.json: Whispers of the Wild - adventure, schema 2.1, seed 256.
- aether-frontend/public/fixtures/tower.json: Stairway to the Stars - platformer, schema 2.0, seed 684486263.
- aether-frontend/public/fixtures/village.json: The Woodland Remedy - adventure, schema 2.1, seed 42.

- src/game/sample-*.json: v1 arena sample/negative fixture inputs for different attacks, layouts, enemies and objectives.
- public/fallback/manifest.json and subfolders: packaged saved arena result/spec/QA/events metadata for offline demonstration.
- public/assets/registry.json: platformer texture/background roles, animation frames and expected file hashes.
- public/assets/platformer/*.png and LICENSE files: bundled platformer art and source terms.
- public/assets/adventure/registry.json: older Kenney adventure texture metadata.
- public/assets/adventure/catalog.json: coherent semantic pack/asset/terrain/animation/license catalog.
- public/assets/adventure/library/*: selected source/derived CC0 art and retained license/source records.
- public/assets/README.md and adventure/README.md: asset provenance and usage notes.
- aether-backend/data/app.db: local SQLite jobs/events. app.db-wal and app.db-shm are SQLite journal/shared-memory companions when present.
- aether-backend/artifacts/{UUID}/*: persisted job decisions/specs/validation/QA/screenshots, not code automatically invented by the model.
- aether-backend/artifacts/asset-imports/*: downloaded/extracted vendor resources and demo source; exclude these from team-authored coding-effort claims.
- docs/evidence/* and docs/eval/*: dated experiment outputs and captured decisions; keep fixture, fresh live, recovered live and replay categories distinct.
- backend runs/*.log and iteration server logs: operational diagnostic output.
- venv, node_modules, dist, __pycache__, .pytest_cache, .tmp: dependencies or generated files. Many are tracked in this repository, but they are not the maintained source architecture.

## Repository documentation inventory

These documents vary in age. Titles are descriptions, not current implementation guarantees.

- docs/api-contract.md: AETHER REST API Contract (`/api/v1`). Historical baseline; superseded by current source.
- docs/architecture.md: AETHER Architecture Specification.
- docs/ASSET_LIBRARY_EXPANSION.md: Adventure asset library expansion — 2026-10-21.
- docs/CODEBASE_MAP.md: AETHER Codebase Map & 60% Milestone Gap Analysis. Historical baseline; superseded by current source.
- docs/DECISIONS.md: Architectural & Engineering Decisions.
- docs/DEMO_RUNBOOK.md: AETHER Live Demo Runbook (Phase 6 / Blueprint Section 15.3).
- docs/DEVELOPMENT_PROGRESS.md: Aether development progress.
- docs/DOCUMENT4_OUTLINE.md: Capstone Document 4 Outline & Evidence Traceability Matrix.
- docs/ENGINE_CAPABILITIES.md: What Aether can create today.
- docs/EVAL_PLANNER.md: AETHER Real-Model Planner Evaluation Report.
- docs/EVAL_RESULTS.md: AETHER Pipeline Evaluation Results.
- docs/FINAL_CHECKLIST.md: AETHER 60% Milestone — Final Verification Checklist.
- docs/GameIR-v1.md: GameIR v1.0 Specification Contract.
- docs/HANDOVER.md: AETHER System Handover Guide (Teammate Reference).
- docs/HOW_TO_RUN.md: How to Run AETHER (Operational Guide).
- docs/ITERATION10_RESULTS.md: Iteration 10 — generation reliability and targeted gameplay repair.
- docs/ITERATION2_AUDIT.md: Iteration 2 audit and defect backlog.
- docs/ITERATION2_RESULTS.md: Iteration 2: generation fidelity, gameplay and creator UX.
- docs/ITERATION3_RESULTS.md: Iteration 3 — level design and campaign progression.
- docs/ITERATION4_RESULTS.md: Iteration 4 — composable gameplay systems.
- docs/ITERATION5_RESULTS.md: Iteration 5 — multi-genre adventure generation.
- docs/ITERATION6_RESULTS.md: Iteration 6 — deliberate adventure worlds.
- docs/ITERATION7_RESULTS.md: Iteration 7 — semantic composition and arcade runners.
- docs/ITERATION8_RESULTS.md: Iteration 8 — arcade design, difficulty and presentation.
- docs/ITERATION9_RESULTS.md: Iteration 9 - compositional behavior contracts and reliable handoffs.
- docs/LIMITATIONS.md: AETHER System Limitations & Engineering Boundaries. Historical baseline; superseded by current source.
- docs/MASTER_PLAN.md: MASTER PLAN: autonomous execution for the 60% milestone.
- docs/MODULE_OWNERSHIP.md: AETHER Module Ownership & Viva Examination Guide. Historical baseline; superseded by current source.
- docs/PLATFORMER_EVALUATION.md: Platformer evaluation results â€” 2026-10-20.
- docs/PLATFORMER_RUNBOOK.md: Platformer evaluation runbook.
- docs/PROGRESS.md: AETHER 60% Milestone Autonomous Progress Tracker.
- docs/PROJECT_GUIDE.md: AETHER Comprehensive Engineering & Project Guide.
- docs/QA_CHECKS.md: AETHER Browser QA Verification Suite (17 Spec-Level Checks).
- docs/QA_HOOK.md: AETHER Browser QA Test Hook Specification.
- docs/REPAIR_LOOP.md: AETHER Bounded Parameter Self-Repair Loop.
- docs/TEST_REPORT.md: AETHER Comprehensive Test & Verification Report.

## Artifact dictionary

Artifact availability is family/stage dependent. A missing file can mean the job failed before that phase or the adapter does not write that artifact.

- semantic_intent.json: Interpreted control/genre/requirements and interpretation provenance.
- capability_compatibility.json: Deterministic supported-control/conflict decision and capability catalog.
- game_intent.json: Family summary and requested gameplay; not identical to the semantic Intent contract.
- model_design.json: Captured design candidate or serialized typed design depending on adapter; consult validation_attempts for raw candidates.
- provider.json: Designer model/provenance/validation information; interpretation provenance also lives in semantic_intent.
- design_validation.json: Original/correction candidates and errors, or a failed planning boundary.
- design_normalization.json: Inspected local field/dependency transformations.
- interpretation_guard.json: Adventure explicit exclusion/resource/text guards.
- game_design.json: Typed selected design before final layout correction.
- final_design.json: Design after supported local correction/rebuild.
- game_ir_v2.json: Concrete current runtime spec; internal schema can be 2.0, 2.1 or 2.2.
- world_plan.json: Adventure spatial methods, zones and actor relationships.
- validation.json: Static geometry/connectivity/resource/configuration evidence.
- requirement_report.json: Family/phrase coverage, construction and selected runtime evidence.
- semantic_requirement_report.json: Semantic source requirements bound to actual IR witnesses and named QA.
- asset_manifest.json: Registered platformer assets or resolved adventure resources.
- asset_selection.json: Adventure resolved coherent family/actor resources.
- asset_export_manifest.json: Selected allowed resource files and licenses, not a complete playable game package.
- asset_validation.json: Hash/dimension/frame/license/reference integrity checks.
- build_manifest.json: Adapter, schema, seed, URL and selected construction/runtime metadata.
- repair_report.json: Bounded correction history and stated budget; shape differs by family.
- qa_report_initial.json: Original browser result in adapters that preserve it under this name.
- qa_report.json: Latest primary browser result.
- qa_repair_N.json: Browser retest after an eligible platformer layout correction.
- qa_retest_N.json: Explicit API re-verification result without new model inference.
- diagnosis.json: Failed checks and applied/unsupported repair information.
- outcome.json: Final state and selected elapsed/verification metadata when adapter writes it.
- qa_progress.json: Incremental checks written by certain QA runners.
- gameplay.png/environment.png/failure.png: Browser screenshots from particular QA paths, not automated aesthetic scores.
- agent_trace.jsonl: V1 chronological JSON-lines trace; not proof of a fleet of autonomous AI agents.
- game_ir_v1.json/game_ir_v2.json/game_ir_v3.json in v1: Initial/first-repair/second-repair v1 arena specs; filename counter is not schema version.
- qa_report_attempt_N.json: V1 QA results for the initial build and at most two repair rounds.