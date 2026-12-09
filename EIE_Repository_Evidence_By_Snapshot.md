# EIE repository evidence by source snapshot

The scope contains the 112 saved repository leads plus OpenAI/math, Layla’s llm-ltm mini-app, and ABY’s two submodule repositories. Each entry retains the earlier reason for listing it where that reason was recorded. Commit hashes identify the exact snapshots inspected.

This is a record of sampled source and documentation. Linked symbols are source locations. Specific behaviors are stated separately where traced. These entries establish only what the linked files show. The review did not execute code, inspect compiled binaries or access implementations behind hosted calls.

- [Original 6 November change check](https://chatgpt.com/library?file_id=libfile_f3e011d09aec819183679e7644a73b84&account_id=personal)
- [7 November recheck](https://chatgpt.com/library?file_id=libfile_51dfeeafe5788191b39a023a5fc86d42&account_id=personal)
- [Saved repository list and licenses](https://chatgpt.com/library?file_id=libfile_e92853d579f0819192a505ea8ce73570&account_id=personal)

## 1. seddiqbenterki/albi

**Earlier listing.** Hypothesis testing and retaining failed or incomplete work.

Recursive file inventory. 4 files read at [`c4352c138a87`](https://github.com/seddiqbenterki/albi/tree/c4352c138a873d23cb323939f26e158ff69036b0).

- The session loader reads saved JSON and restores hypotheses and learned constraints. [Source](https://github.com/seddiqbenterki/albi/blob/c4352c138a873d23cb323939f26e158ff69036b0/cascade_popper/loop.py#L367)
- [cascade_popper/tester.py](https://github.com/seddiqbenterki/albi/blob/c4352c138a873d23cb323939f26e158ff69036b0/cascade_popper/tester.py#L39) — `_check_swipl`
- [cascade_popper/capture_session.py](https://github.com/seddiqbenterki/albi/blob/c4352c138a873d23cb323939f26e158ff69036b0/cascade_popper/capture_session.py#L33) — `SessionCapture`
- [cascade_popper/cascade_generator.py](https://github.com/seddiqbenterki/albi/blob/c4352c138a873d23cb323939f26e158ff69036b0/cascade_popper/cascade_generator.py#L53) — `CascadeHypothesisGenerator`
- [cascade_popper/loop.py](https://github.com/seddiqbenterki/albi/blob/c4352c138a873d23cb323939f26e158ff69036b0/cascade_popper/loop.py#L311) — `save_session`

## 2. logic-and-learning-lab/Popper

**Earlier listing.** Logic hypothesis generation, testing and pruning.

Recursive file inventory. 4 files read at [`897b08754ca6`](https://github.com/logic-and-learning-lab/Popper/tree/897b08754ca648e9f63a4207028814b3c566e1bb).

- The non-recursive hypothesis generator imports Clingo. [Source](https://github.com/logic-and-learning-lab/Popper/blob/897b08754ca648e9f63a4207028814b3c566e1bb/popper/gen_norec.py#L2)
- The tester imports SWI-Prolog query and consult functions. [Source](https://github.com/logic-and-learning-lab/Popper/blob/897b08754ca648e9f63a4207028814b3c566e1bb/popper/tester.py#L3)
- [examples/synthesis-contains/exs.pl](https://github.com/logic-and-learning-lab/Popper/blob/897b08754ca648e9f63a4207028814b3c566e1bb/examples/synthesis-contains/exs.pl)
- [popper/loop.py](https://github.com/logic-and-learning-lab/Popper/blob/897b08754ca648e9f63a4207028814b3c566e1bb/popper/loop.py#L13) — `load_generator`
- [popper/tester.py](https://github.com/logic-and-learning-lab/Popper/blob/897b08754ca648e9f63a4207028814b3c566e1bb/popper/tester.py#L61) — `parse_rule`
- [popper/gen_norec.py](https://github.com/logic-and-learning-lab/Popper/blob/897b08754ca648e9f63a4207028814b3c566e1bb/popper/gen_norec.py#L35) — `Generator`

## 3. MineDojo/Voyager

**Earlier listing.** Generated skill libraries, failed-task records and checkpoint resume.

Recursive file inventory. 3 files read at [`55e45a880755`](https://github.com/MineDojo/Voyager/tree/55e45a880755d0c8c66ca7fb5fe7962ac8974f89).

- The skill manager saves generated program code for later retrieval. [Source](https://github.com/MineDojo/Voyager/blob/55e45a880755d0c8c66ca7fb5fe7962ac8974f89/voyager/agents/skill.py#L61)
- [voyager/agents/skill.py](https://github.com/MineDojo/Voyager/blob/55e45a880755d0c8c66ca7fb5fe7962ac8974f89/voyager/agents/skill.py#L102) — `generate_skill_description`
- [voyager/env/bridge.py](https://github.com/MineDojo/Voyager/blob/55e45a880755d0c8c66ca7fb5fe7962ac8974f89/voyager/env/bridge.py#L73) — `check_process`
- [voyager/voyager.py](https://github.com/MineDojo/Voyager/blob/55e45a880755d0c8c66ca7fb5fe7962ac8974f89/voyager/voyager.py#L203) — `step`

## 4. officialgr/agent-artificium

**Earlier listing.** Agent life loop, workspaces, tool loading and context recovery.

Recursive file inventory. 4 files read at [`6c391f33a6b3`](https://github.com/officialgr/agent-artificium/tree/6c391f33a6b3cb94da27cc6d151192ad2aabfecb).

- The recovery function uses a model engine to summarize conversation context. [Source](https://github.com/officialgr/agent-artificium/blob/6c391f33a6b3cb94da27cc6d151192ad2aabfecb/artificium-code/artificium/recovery.py#L56)
- The bundled tool implements scheduling. [Source](https://github.com/officialgr/agent-artificium/blob/6c391f33a6b3cb94da27cc6d151192ad2aabfecb/mind/tools/scheduler.py#L55)
- [artificium-code/artificium/tool_loader.py](https://github.com/officialgr/agent-artificium/blob/6c391f33a6b3cb94da27cc6d151192ad2aabfecb/artificium-code/artificium/tool_loader.py#L14) — `load_mind_tool`
- [mind/tools/scheduler.py](https://github.com/officialgr/agent-artificium/blob/6c391f33a6b3cb94da27cc6d151192ad2aabfecb/mind/tools/scheduler.py#L33) — `_parse_time`
- [artificium-code/artificium/recovery.py](https://github.com/officialgr/agent-artificium/blob/6c391f33a6b3cb94da27cc6d151192ad2aabfecb/artificium-code/artificium/recovery.py#L20) — `repairable`
- [artificium-code/artificium/runtime.py](https://github.com/officialgr/agent-artificium/blob/6c391f33a6b3cb94da27cc6d151192ad2aabfecb/artificium-code/artificium/runtime.py#L180) — `_last_checkpoint`

## 5. langchain-ai/langgraph

**Earlier listing.** Checkpoints, alternate execution branches and resumption.

Recursive file inventory. 4 files read at [`e5e37b5d70db`](https://github.com/langchain-ai/langgraph/tree/e5e37b5d70dbfd93c7006bd90a658c6179a95946).

- [libs/cli/langgraph_cli/archive.py](https://github.com/langchain-ai/langgraph/blob/e5e37b5d70dbfd93c7006bd90a658c6179a95946/libs/cli/langgraph_cli/archive.py#L63) — `create_archive`
- [libs/cli/generate_schema.py](https://github.com/langchain-ai/langgraph/blob/e5e37b5d70dbfd93c7006bd90a658c6179a95946/libs/cli/generate_schema.py#L137) — `generate_schema`
- [libs/checkpoint/README.md](https://github.com/langchain-ai/langgraph/blob/e5e37b5d70dbfd93c7006bd90a658c6179a95946/libs/checkpoint/README.md)
- [libs/langgraph/langgraph/runtime.py](https://github.com/langchain-ai/langgraph/blob/e5e37b5d70dbfd93c7006bd90a658c6179a95946/libs/langgraph/langgraph/runtime.py#L160) — `State`

## 6. PierreSenellart/provsql

**Earlier listing.** Database result provenance and retained rows in a division-by-zero case.

Recursive file inventory. 4 files read at [`23935cc8018f`](https://github.com/PierreSenellart/provsql/tree/23935cc8018f1593edee9eb115272aef5019e15d).

- [doc/tutorial/generate.pl](https://github.com/PierreSenellart/provsql/blob/23935cc8018f1593edee9eb115272aef5019e15d/doc/tutorial/generate.pl)
- [src/provenance_evaluate.c](https://github.com/PierreSenellart/provsql/blob/23935cc8018f1593edee9eb115272aef5019e15d/src/provenance_evaluate.c)
- [src/ConjugatePosterior.cpp](https://github.com/PierreSenellart/provsql/blob/23935cc8018f1593edee9eb115272aef5019e15d/src/ConjugatePosterior.cpp#L52) — `ParsedObservation`
- [src/BooleanCircuit.cpp](https://github.com/PierreSenellart/provsql/blob/23935cc8018f1593edee9eb115272aef5019e15d/src/BooleanCircuit.cpp#L538) — `KarpLubyState`

## 7. JROChub/power_house

**Earlier listing.** Deterministic replay, ancestry ordering and proof-memory capsules.

Recursive file inventory. 5 files read at [`d5d0f7013a6b`](https://github.com/JROChub/power_house/tree/d5d0f7013a6bc7563fe32e42f16c7725c1d1dd21).

- Rootprint orders stored branches using their parent links and hashes the resulting projection. [Source](https://github.com/JROChub/power_house/blob/d5d0f7013a6bc7563fe32e42f16c7725c1d1dd21/src/provenance/rootprint.rs#L444)
- [scripts/generate_rpc_cluster.py](https://github.com/JROChub/power_house/blob/d5d0f7013a6bc7563fe32e42f16c7725c1d1dd21/scripts/generate_rpc_cluster.py#L25) — `parse_args`
- [scripts/token_migration_dry_run.sh](https://github.com/JROChub/power_house/blob/d5d0f7013a6bc7563fe32e42f16c7725c1d1dd21/scripts/token_migration_dry_run.sh)
- [publicpower/vendor/lucide/rotate-ccw.mjs](https://github.com/JROChub/power_house/blob/d5d0f7013a6bc7563fe32e42f16c7725c1d1dd21/publicpower/vendor/lucide/rotate-ccw.mjs)
- [src/memory/capsule.rs](https://github.com/JROChub/power_house/blob/d5d0f7013a6bc7563fe32e42f16c7725c1d1dd21/src/memory/capsule.rs#L161) — `ReplayExpected`
- [src/provenance/rootprint.rs](https://github.com/JROChub/power_house/blob/d5d0f7013a6bc7563fe32e42f16c7725c1d1dd21/src/provenance/rootprint.rs#L65) — `RootprintReplayBranch`

## 8. 8Dionysus/aoa-session-memory

**Earlier listing.** Raw session evidence, failed work and source-linked records.

Recursive file inventory. 4 files read at [`0d0a00e5c9f7`](https://github.com/8Dionysus/aoa-session-memory/tree/0d0a00e5c9f7a0bf164e15237205e836048a1c17).

- [scripts/aoa_session_memory_import.py](https://github.com/8Dionysus/aoa-session-memory/blob/0d0a00e5c9f7a0bf164e15237205e836048a1c17/scripts/aoa_session_memory_import.py#L26) — `parse_date_arg`
- [scripts/aoa_session_memory_entity_usage_parsers.py](https://github.com/8Dionysus/aoa-session-memory/blob/0d0a00e5c9f7a0bf164e15237205e836048a1c17/scripts/aoa_session_memory_entity_usage_parsers.py#L25) — `tool_name_from_payload`
- [scripts/aoa_session_hook.py](https://github.com/8Dionysus/aoa-session-memory/blob/0d0a00e5c9f7a0bf164e15237205e836048a1c17/scripts/aoa_session_hook.py#L255) — `launch_dispatcher`
- [scripts/aoa_epistemic_action_event_chain.py](https://github.com/8Dionysus/aoa-session-memory/blob/0d0a00e5c9f7a0bf164e15237205e836048a1c17/scripts/aoa_epistemic_action_event_chain.py#L533) — `_validate_observation_window`

## 9. 42amps/stateframe

**Earlier listing.** Task ledger, rejected options and handoff.

Recursive file inventory. 5 files read at [`e10d2b694a6b`](https://github.com/42amps/stateframe/tree/e10d2b694a6bb1211952b6963f2191515602cb93).

- The extractor takes a transcript and produces task state through a model provider. [Source](https://github.com/42amps/stateframe/blob/e10d2b694a6bb1211952b6963f2191515602cb93/lib/extraction/task-state-extractor.ts#L72)
- [lib/extraction/task-state-extractor.ts](https://github.com/42amps/stateframe/blob/e10d2b694a6bb1211952b6963f2191515602cb93/lib/extraction/task-state-extractor.ts#L72) — `extractTaskStateFromTranscript`
- [lib/ledger/file-ledger-store.ts](https://github.com/42amps/stateframe/blob/e10d2b694a6bb1211952b6963f2191515602cb93/lib/ledger/file-ledger-store.ts#L56) — `readLedgerFile`
- [lib/db/task-state-ledger-repository.ts](https://github.com/42amps/stateframe/blob/e10d2b694a6bb1211952b6963f2191515602cb93/lib/db/task-state-ledger-repository.ts#L199) — `getStateItemsForTask`
- [lib/handoff/generate-handoff-packet.ts](https://github.com/42amps/stateframe/blob/e10d2b694a6bb1211952b6963f2191515602cb93/lib/handoff/generate-handoff-packet.ts#L18) — `generateHandoffPacket`
- [app/tasks/[taskId]/session/new/page.tsx](https://github.com/42amps/stateframe/blob/e10d2b694a6bb1211952b6963f2191515602cb93/app/tasks/%5BtaskId%5D/session/new/page.tsx#L63) — `loadTask`

## 10. jimy-r/agent-workspace-architecture

**Earlier listing.** Workspace roles, typed memory, rejection history and audit.

Recursive file inventory. 3 files read at [`fbe6bb0e606a`](https://github.com/jimy-r/agent-workspace-architecture/tree/fbe6bb0e606aa4a2baa3426b24f4db57d1ce84c1).

- [tools/workspace_check.py](https://github.com/jimy-r/agent-workspace-architecture/blob/fbe6bb0e606aa4a2baa3426b24f4db57d1ce84c1/tools/workspace_check.py#L148) — `Check`
- [samples/scripts/ghost_token_counter.py](https://github.com/jimy-r/agent-workspace-architecture/blob/fbe6bb0e606aa4a2baa3426b24f4db57d1ce84c1/samples/scripts/ghost_token_counter.py#L64) — `approx_tokens`
- [samples/scripts/audit_ledger.py](https://github.com/jimy-r/agent-workspace-architecture/blob/fbe6bb0e606aa4a2baa3426b24f4db57d1ce84c1/samples/scripts/audit_ledger.py#L83) — `latest_state`

## 11. Pvragon/ai-workspace-reference

**Earlier listing.** Layered workspaces and Markdown memory.

Recursive file inventory. 5 files read at [`89deed840abb`](https://github.com/Pvragon/ai-workspace-reference/tree/89deed840abbcebc16db07b69fd180fd1f876a79).

- [README.md](https://github.com/Pvragon/ai-workspace-reference/blob/89deed840abbcebc16db07b69fd180fd1f876a79/README.md)
- [team-lib/skills/_workspace-developer/generate-release-notes/generate_release_notes.py](https://github.com/Pvragon/ai-workspace-reference/blob/89deed840abbcebc16db07b69fd180fd1f876a79/team-lib/skills/_workspace-developer/generate-release-notes/generate_release_notes.py#L19) — `load_history`
- [team-lib/executions/archive_old_transcripts.sh](https://github.com/Pvragon/ai-workspace-reference/blob/89deed840abbcebc16db07b69fd180fd1f876a79/team-lib/executions/archive_old_transcripts.sh)
- [team-lib/skills/skill-autoresearch/evaluators/output-style-v2/fixture/rotate_logs.py](https://github.com/Pvragon/ai-workspace-reference/blob/89deed840abbcebc16db07b69fd180fd1f876a79/team-lib/skills/skill-autoresearch/evaluators/output-style-v2/fixture/rotate_logs.py#L27) — `prune_archives`
- [team-lib/_admin/setup_workspace.sh](https://github.com/Pvragon/ai-workspace-reference/blob/89deed840abbcebc16db07b69fd180fd1f876a79/team-lib/_admin/setup_workspace.sh)

## 12. raphaeltm/simple-agent-manager

**Earlier listing.** Workspace snapshots, conversation forks and session recovery.

Recursive file inventory. 4 files read at [`b830b1d735de`](https://github.com/raphaeltm/simple-agent-manager/tree/b830b1d735de75494717e33b7e9df458cb7cce32).

- [apps/api/src/durable-objects/ai-token-budget-counter.ts](https://github.com/raphaeltm/simple-agent-manager/blob/b830b1d735de75494717e33b7e9df458cb7cce32/apps/api/src/durable-objects/ai-token-budget-counter.ts#L10) — `AiTokenBudgetCounter`
- [scripts/deploy/d1-migration-read-retry.ts](https://github.com/raphaeltm/simple-agent-manager/blob/b830b1d735de75494717e33b7e9df458cb7cce32/scripts/deploy/d1-migration-read-retry.ts#L3) — `ReadDependencies`
- [scripts/deploy/generate-keys.ts](https://github.com/raphaeltm/simple-agent-manager/blob/b830b1d735de75494717e33b7e9df458cb7cce32/scripts/deploy/generate-keys.ts#L22) — `generateEncryptionKey`
- [experiments/harness-eval/models.ts](https://github.com/raphaeltm/simple-agent-manager/blob/b830b1d735de75494717e33b7e9df458cb7cce32/experiments/harness-eval/models.ts#L65) — `buildGatewayUrl`

## 13. Tq-1/never-lose-context-skill

**Earlier listing.** Checkpoints, hashes and Git snapshots for handoff.

Recursive file inventory. 1 file read at [`f4bdbc3e9756`](https://github.com/Tq-1/never-lose-context-skill/tree/f4bdbc3e9756d9fdf9361070417ea010ce24435e).

- [skills/context-keeper/scripts/_core_parts/20_checkpoint.py](https://github.com/Tq-1/never-lose-context-skill/blob/f4bdbc3e9756d9fdf9361070417ea010ce24435e/skills/context-keeper/scripts/_core_parts/20_checkpoint.py#L1) — `checkpoint_project`

## 14. zeyu-j/centricmem-skill

**Earlier listing.** Workspace memory lead.

Recursive file inventory. 1 file read at [`25c3253f2014`](https://github.com/zeyu-j/centricmem-skill/tree/25c3253f20147a77e9a096cea4c74dc433ec76a1).

- [mimocode/centricmem.ts](https://github.com/zeyu-j/centricmem-skill/blob/25c3253f20147a77e9a096cea4c74dc433ec76a1/mimocode/centricmem.ts#L83) — `readToken`

## 15. ArHiKa/LatexSolver

**Earlier listing.** One of the five initial LaTeX Solver and engine-feature search leads.

Recursive file inventory. 2 files read at [`e24b0253e64c`](https://github.com/ArHiKa/LatexSolver/tree/e24b0253e64c1918eb368a73d46f81169cad132b).

- [public_html/index.html](https://github.com/ArHiKa/LatexSolver/blob/e24b0253e64c1918eb368a73d46f81169cad132b/public_html/index.html)
- [public_html/solve_2.0.js](https://github.com/ArHiKa/LatexSolver/blob/e24b0253e64c1918eb368a73d46f81169cad132b/public_html/solve_2.0.js#L510) — `checkForIlligal`

## 16. N0tA1dan/latex-solver

**Earlier listing.** One of the five initial LaTeX Solver and engine-feature search leads.

Recursive file inventory. 3 files read at [`bf200811b981`](https://github.com/N0tA1dan/latex-solver/tree/bf200811b981968787aa28939af404cf8b7023c5).

- The parser imports the local lexer interface. [Source](https://github.com/N0tA1dan/latex-solver/blob/bf200811b981968787aa28939af404cf8b7023c5/src/parser.cpp#L2)
- [src/lexer.cpp](https://github.com/N0tA1dan/latex-solver/blob/bf200811b981968787aa28939af404cf8b7023c5/src/lexer.cpp)
- [src/solver.cpp](https://github.com/N0tA1dan/latex-solver/blob/bf200811b981968787aa28939af404cf8b7023c5/src/solver.cpp)
- [src/parser.cpp](https://github.com/N0tA1dan/latex-solver/blob/bf200811b981968787aa28939af404cf8b7023c5/src/parser.cpp)

## 17. Horsocrates/theory-of-systems-coq

**Earlier listing.** One of the five initial LaTeX Solver and engine-feature search leads.

Recursive file inventory. 7 files read at [`8551381c75f5`](https://github.com/Horsocrates/theory-of-systems-coq/tree/8551381c75f53d8a129145f1eb001fe953baab17).

- The Coq source defines an integrity gate over GateSignals. [Source](https://github.com/Horsocrates/theory-of-systems-coq/blob/8551381c75f53d8a129145f1eb001fe953baab17/src/foundation/ERRProcess.v#L81)
- The Coq source declares a zero role. [Source](https://github.com/Horsocrates/theory-of-systems-coq/blob/8551381c75f53d8a129145f1eb001fe953baab17/src/Roles.v#L343)
- [src/CoordinateIntegers.v](https://github.com/Horsocrates/theory-of-systems-coq/blob/8551381c75f53d8a129145f1eb001fe953baab17/src/CoordinateIntegers.v#L44) — `fd_to_Z`
- [src/Roles.v](https://github.com/Horsocrates/theory-of-systems-coq/blob/8551381c75f53d8a129145f1eb001fe953baab17/src/Roles.v#L166) — `role_level_valid`
- [src/Expressions.v](https://github.com/Horsocrates/theory-of-systems-coq/blob/8551381c75f53d8a129145f1eb001fe953baab17/src/Expressions.v#L16) — `Var`
- [src/foundation/ERRProcess.v](https://github.com/Horsocrates/theory-of-systems-coq/blob/8551381c75f53d8a129145f1eb001fe953baab17/src/foundation/ERRProcess.v#L81) — `compute_gate`
- [src/foundation/FormerWallsLedger.v](https://github.com/Horsocrates/theory-of-systems-coq/blob/8551381c75f53d8a129145f1eb001fe953baab17/src/foundation/FormerWallsLedger.v#L46) — `Wall`
- [src/CauchyProcessBridge.v](https://github.com/Horsocrates/theory-of-systems-coq/blob/8551381c75f53d8a129145f1eb001fe953baab17/src/CauchyProcessBridge.v#L51) — `to_CauchySeq`
- [src/Catalan_recurrence.v](https://github.com/Horsocrates/theory-of-systems-coq/blob/8551381c75f53d8a129145f1eb001fe953baab17/src/Catalan_recurrence.v#L72) — `first_return_aux`

## 18. encryptogroup/ABY

**Earlier listing.** One of the five initial LaTeX Solver and engine-feature search leads.

Recursive file inventory. 3 files read at [`804021c8fb7a`](https://github.com/encryptogroup/ABY/tree/804021c8fb7a5b84b5340ff2cdf31fdd7c75fe49).

- This zero_gate variable comes from a constant circuit-gate constructor. [Source](https://github.com/encryptogroup/ABY/blob/804021c8fb7a5b84b5340ff2cdf31fdd7c75fe49/src/abycore/circuit/booleancircuits.cpp#L2994)
- The manifest declares ENCRYPTO_utils and OTExtension submodules. [Source](https://github.com/encryptogroup/ABY/blob/804021c8fb7a5b84b5340ff2cdf31fdd7c75fe49/.gitmodules#L1)
- [.gitmodules](https://github.com/encryptogroup/ABY/blob/804021c8fb7a5b84b5340ff2cdf31fdd7c75fe49/.gitmodules)
- [src/abycore/circuit/arithmeticcircuits.cpp](https://github.com/encryptogroup/ABY/blob/804021c8fb7a5b84b5340ff2cdf31fdd7c75fe49/src/abycore/circuit/arithmeticcircuits.cpp)
- [src/abycore/circuit/booleancircuits.cpp](https://github.com/encryptogroup/ABY/blob/804021c8fb7a5b84b5340ff2cdf31fdd7c75fe49/src/abycore/circuit/booleancircuits.cpp)

## 19. peteromallet/Arnold

**Earlier listing.** One of the five initial LaTeX Solver and engine-feature search leads.

Recursive file inventory. 6 files read at [`481591680553`](https://github.com/peteromallet/Arnold/tree/4815916805531030f062fc1c10bcc9f9cd10a40f).

- The projector returns a stored state snapshot from a journal event payload. [Source](https://github.com/peteromallet/Arnold/blob/4815916805531030f062fc1c10bcc9f9cd10a40f/arnold/kernel/fold.py#L64)
- [arnold/kernel/fold.py](https://github.com/peteromallet/Arnold/blob/4815916805531030f062fc1c10bcc9f9cd10a40f/arnold/kernel/fold.py#L64) — `last_state_snapshot_projector`
- [arnold/runtime/semantic_replay.py](https://github.com/peteromallet/Arnold/blob/4815916805531030f062fc1c10bcc9f9cd10a40f/arnold/runtime/semantic_replay.py#L188) — `semantic_replay_journal`
- [arnold_pipelines/megaplan/cloud/repair_recurrence.py](https://github.com/peteromallet/Arnold/blob/4815916805531030f062fc1c10bcc9f9cd10a40f/arnold_pipelines/megaplan/cloud/repair_recurrence.py#L215) — `_parse_when`
- [.codex-tmp-timeout/main-agent-loop.py](https://github.com/peteromallet/Arnold/blob/4815916805531030f062fc1c10bcc9f9cd10a40f/.codex-tmp-timeout/main-agent-loop.py#L45) — `AgentRequest`
- [scripts/generate_arnold_docs.py](https://github.com/peteromallet/Arnold/blob/4815916805531030f062fc1c10bcc9f9cd10a40f/scripts/generate_arnold_docs.py#L91) — `_provenance_header`
- [scripts/check_recovery_topology_surfaces.py](https://github.com/peteromallet/Arnold/blob/4815916805531030f062fc1c10bcc9f9cd10a40f/scripts/check_recovery_topology_surfaces.py#L207) — `_validate_non_live`

## 20. stskeeps/HyCC

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`05c05201f91f`](https://github.com/stskeeps/HyCC/tree/05c05201f91f0d8718be4683151effde93bf244c).

- [src/cbmc-gc/simple_lexer.cpp](https://github.com/stskeeps/HyCC/blob/05c05201f91f0d8718be4683151effde93bf244c/src/cbmc-gc/simple_lexer.cpp)
- [src/cbmc/src/java_bytecode/mz_zip_archive.cpp](https://github.com/stskeeps/HyCC/blob/05c05201f91f0d8718be4683151effde93bf244c/src/cbmc/src/java_bytecode/mz_zip_archive.cpp#L19) — `mz_zip_archive_statet`
- [src/libcircuit/simple_circuit_gate.cpp](https://github.com/stskeeps/HyCC/blob/05c05201f91f0d8718be4683151effde93bf244c/src/libcircuit/simple_circuit_gate.cpp)
- [src/cbmc-gc/ssa_to_circuit/arithmetic.cpp](https://github.com/stskeeps/HyCC/blob/05c05201f91f0d8718be4683151effde93bf244c/src/cbmc-gc/ssa_to_circuit/arithmetic.cpp#L58) — `arith_symbol_entryt`

## 21. encryptogroup/linearPFE

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`3d5a194078a5`](https://github.com/encryptogroup/linearPFE/tree/3d5a194078a5b18888e474a15ddd0fefa3bba007).

- [src/abycore/circuit/arithmeticcircuits.cpp](https://github.com/encryptogroup/linearPFE/blob/3d5a194078a5b18888e474a15ddd0fefa3bba007/src/abycore/circuit/arithmeticcircuits.cpp)

## 22. encryptogroup/VASA

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 3 files read at [`828a6a7e07e5`](https://github.com/encryptogroup/VASA/tree/828a6a7e07e5089b9185b677d6c5ae7fb97c7ec2).

- [SCI/src/Millionaire/bit-triple-generator.h](https://github.com/encryptogroup/VASA/blob/828a6a7e07e5089b9185b677d6c5ae7fb97c7ec2/SCI/src/Millionaire/bit-triple-generator.h#L70) — `TripleGenerator`
- [ABY/src/abycore/sharing/aes_processors/aesni_halfgate_processors.cpp](https://github.com/encryptogroup/VASA/blob/828a6a7e07e5089b9185b677d6c5ae7fb97c7ec2/ABY/src/abycore/sharing/aes_processors/aesni_halfgate_processors.cpp#L69) — `HalfGateGarbler`
- [ABY/src/abycore/circuit/arithmeticcircuits.cpp](https://github.com/encryptogroup/VASA/blob/828a6a7e07e5089b9185b677d6c5ae7fb97c7ec2/ABY/src/abycore/circuit/arithmeticcircuits.cpp)

## 23. encryptogroup/FLUENT

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`0365d0f5a375`](https://github.com/encryptogroup/FLUENT/tree/0365d0f5a37544e75c253dfaef8970301ecabdb2).

- [aby/src/abycore/circuit/arithmeticcircuits.cpp](https://github.com/encryptogroup/FLUENT/blob/0365d0f5a37544e75c253dfaef8970301ecabdb2/aby/src/abycore/circuit/arithmeticcircuits.cpp)
- [spfe/src/ConvertGateInserter.zig](https://github.com/encryptogroup/FLUENT/blob/0365d0f5a37544e75c253dfaef8970301ecabdb2/spfe/src/ConvertGateInserter.zig#L182) — `processGates`
- [xls/xls/passes/token_provenance_analysis_test.cc](https://github.com/encryptogroup/FLUENT/blob/0365d0f5a37544e75c253dfaef8970301ecabdb2/xls/xls/passes/token_provenance_analysis_test.cc#L42) — `TokenProvenanceAnalysisTest`
- [spfe/src/BristolParser.zig](https://github.com/encryptogroup/FLUENT/blob/0365d0f5a37544e75c253dfaef8970301ecabdb2/spfe/src/BristolParser.zig#L17) — `parseBristol`

## 24. coasys/ad4m

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`27f7f91a8412`](https://github.com/coasys/ad4m/tree/27f7f91a84126862a65274d065607c74eab76a15).

- [docker/generate-seed.mjs](https://github.com/coasys/ad4m/blob/27f7f91a84126862a65274d065607c74eab76a15/docker/generate-seed.mjs#L30) — `base58Encode`
- [tests/js/helpers/sfu/scenarios/w5-turn-fallback.ts](https://github.com/coasys/ad4m/blob/27f7f91a84126862a65274d065607c74eab76a15/tests/js/helpers/sfu/scenarios/w5-turn-fallback.ts#L137) — `sleep`
- [scripts/we-agent-tools-cache.test.sh](https://github.com/coasys/ad4m/blob/27f7f91a84126862a65274d065607c74eab76a15/scripts/we-agent-tools-cache.test.sh)
- [rust-executor/src/perspective_snapshot.rs](https://github.com/coasys/ad4m/blob/27f7f91a84126862a65274d065607c74eab76a15/rust-executor/src/perspective_snapshot.rs#L56) — `internal_token`

## 25. youngbryan97/aura

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`a294a0583965`](https://github.com/youngbryan97/aura/tree/a294a0583965fd2a68cccc03375599b392078b51).

- [ARCHITECTURE.md](https://github.com/youngbryan97/aura/blob/a294a0583965fd2a68cccc03375599b392078b51/ARCHITECTURE.md)

## 26. Haoyu-Alan-Ji/NFlow

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`95fdfae3e3c7`](https://github.com/Haoyu-Alan-Ji/NFlow/tree/95fdfae3e3c779bc8bc9f957c3787e9d6a9c5b50).

- [Python/checkpoint_rule.py](https://github.com/Haoyu-Alan-Ji/NFlow/blob/95fdfae3e3c779bc8bc9f957c3787e9d6a9c5b50/Python/checkpoint_rule.py#L331) — `predict_lasso_recovery_score_from_record`
- [Python/model.py](https://github.com/Haoyu-Alan-Ji/NFlow/blob/95fdfae3e3c779bc8bc9f957c3787e9d6a9c5b50/Python/model.py#L183) — `split`

## 27. Jij-Inc/ommx

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`c368fb917884`](https://github.com/Jij-Inc/ommx/tree/c368fb917884f83aec968a7f5c17b76fc6894478).

- [python/ommx/tests/test_attached_decision_variable_arithmetic.py](https://github.com/Jij-Inc/ommx/blob/c368fb917884f83aec968a7f5c17b76fc6894478/python/ommx/tests/test_attached_decision_variable_arithmetic.py#L62) — `test_neg_returns_linear_with_negative_coefficient`
- [python/ommx/src/provenance.rs](https://github.com/Jij-Inc/ommx/blob/c368fb917884f83aec968a7f5c17b76fc6894478/python/ommx/src/provenance.rs#L5) — `ProvenanceKind`
- [rust/ommx/src/modeling_label.rs](https://github.com/Jij-Inc/ommx/blob/c368fb917884f83aec968a7f5c17b76fc6894478/rust/ommx/src/modeling_label.rs#L228) — `empty_store_returns_neutral_values`
- [rust/ommx/src/mps/parser.rs](https://github.com/Jij-Inc/ommx/blob/c368fb917884f83aec968a7f5c17b76fc6894478/rust/ommx/src/mps/parser.rs#L156) — `State`

## 28. m-a-d-n-e-s-s/madness

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`73ad2cf893d0`](https://github.com/m-a-d-n-e-s-s/madness/tree/73ad2cf893d0cab67dbeb1340b6c4b8c059fb5a5).

- [src/apps/periodic_old/complexfun.h](https://github.com/m-a-d-n-e-s-s/madness/blob/73ad2cf893d0cab67dbeb1340b6c4b8c059fb5a5/src/apps/periodic_old/complexfun.h#L105) — `abs_square_op`
- [src/madness/mra/commandlineparser.h](https://github.com/m-a-d-n-e-s-s/madness/blob/73ad2cf893d0cab67dbeb1340b6c4b8c059fb5a5/src/madness/mra/commandlineparser.h#L28) — `commandlineparser`
- [src/madness/world/archive_type_names.cc](https://github.com/m-a-d-n-e-s-s/madness/blob/73ad2cf893d0cab67dbeb1340b6c4b8c059fb5a5/src/madness/world/archive_type_names.cc)
- [src/madness/external/elemental/include/elemental/blas-like/level1/Conjugate.hpp](https://github.com/m-a-d-n-e-s-s/madness/blob/73ad2cf893d0cab67dbeb1340b6c4b8c059fb5a5/src/madness/external/elemental/include/elemental/blas-like/level1/Conjugate.hpp)

## 29. Quantum-L9/Gate_SDK

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 5 files read at [`9609f2b55cdb`](https://github.com/Quantum-L9/Gate_SDK/tree/9609f2b55cdb25e708bf1b6b38b152e993079af6).

- The gate client defines an HTTP admission path. [Source](https://github.com/Quantum-L9/Gate_SDK/blob/9609f2b55cdb25e708bf1b6b38b152e993079af6/src/constellation_node_sdk/gate/admission.py#L22)
- [src/constellation_node_sdk/gate/admission.py](https://github.com/Quantum-L9/Gate_SDK/blob/9609f2b55cdb25e708bf1b6b38b152e993079af6/src/constellation_node_sdk/gate/admission.py#L54) — `parse_admission_payload`
- [src/constellation_node_sdk/transport/provenance.py](https://github.com/Quantum-L9/Gate_SDK/blob/9609f2b55cdb25e708bf1b6b38b152e993079af6/src/constellation_node_sdk/transport/provenance.py#L6) — `RoutingProvenance`
- [scripts/generate_schema.py](https://github.com/Quantum-L9/Gate_SDK/blob/9609f2b55cdb25e708bf1b6b38b152e993079af6/scripts/generate_schema.py#L7) — `main`
- [src/constellation_node_sdk/gate_authority/dispatch.py](https://github.com/Quantum-L9/Gate_SDK/blob/9609f2b55cdb25e708bf1b6b38b152e993079af6/src/constellation_node_sdk/gate_authority/dispatch.py#L52) — `GateDispatchTransport`
- [scripts/pip_audit_gated.sh](https://github.com/Quantum-L9/Gate_SDK/blob/9609f2b55cdb25e708bf1b6b38b152e993079af6/scripts/pip_audit_gated.sh)

## 30. o1-labs/proof-systems

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`9227444890bc`](https://github.com/o1-labs/proof-systems/tree/9227444890bc56d63d95ce14b9cbe34e2cf58996).

- [tools/kimchi-visu/src/assets/template.html](https://github.com/o1-labs/proof-systems/blob/9227444890bc56d63d95ce14b9cbe34e2cf58996/tools/kimchi-visu/src/assets/template.html)
- [kimchi-napi/src/gate_vector.rs](https://github.com/o1-labs/proof-systems/blob/9227444890bc56d63d95ce14b9cbe34e2cf58996/kimchi-napi/src/gate_vector.rs#L26) — `GateWires`

## 31. TaceoLabs/co-snarks

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 3 files read at [`b6e99e07fef4`](https://github.com/TaceoLabs/co-snarks/tree/b6e99e07fef4911f0423edc7ed06065fba555f73).

- [co-noir/co-builder/src/types/generators.rs](https://github.com/TaceoLabs/co-snarks/blob/b6e99e07fef4911f0423edc7ed06065fba555f73/co-noir/co-builder/src/types/generators.rs#L35) — `_default_generators_grumpkin`
- [mpc-core/src/protocols/rep3/arithmetic.rs](https://github.com/TaceoLabs/co-snarks/blob/b6e99e07fef4911f0423edc7ed06065fba555f73/mpc-core/src/protocols/rep3/arithmetic.rs#L744) — `arithmetic_xor`
- [mpc-net/src/session.rs](https://github.com/TaceoLabs/co-snarks/blob/b6e99e07fef4911f0423edc7ed06065fba555f73/mpc-net/src/session.rs#L63) — `verify_peer`

## 32. panaali/beyond-sampling

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 2 files read at [`dc6a53eef15d`](https://github.com/panaali/beyond-sampling/tree/dc6a53eef15d1291a65c54d6c6019c65a56fe0ee).

- [algzoo/score.py](https://github.com/panaali/beyond-sampling/blob/dc6a53eef15d1291a65c54d6c6019c65a56fe0ee/algzoo/score.py)
- [m16/estimate.py](https://github.com/panaali/beyond-sampling/blob/dc6a53eef15d1291a65c54d6c6019c65a56fe0ee/m16/estimate.py#L17) — `canonical_input`

## 33. GokulR2003/sara-accelerator

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`35924094de5e`](https://github.com/GokulR2003/sara-accelerator/tree/35924094de5ef95db1e006ba85cd08c4bcd211c1).

- [golden/mac_model.py](https://github.com/GokulR2003/sara-accelerator/blob/35924094de5ef95db1e006ba85cd08c4bcd211c1/golden/mac_model.py#L143) — `step`

## 34. JaimeHW/RSpice

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`bdfec0766670`](https://github.com/JaimeHW/RSpice/tree/bdfec07666703a6f5f4f5f8564b6dddfaa3ebbee).

- [crates/rspice-core-netlist/src/netlist/parser/elements.rs](https://github.com/JaimeHW/RSpice/blob/bdfec07666703a6f5f4f5f8564b6dddfaa3ebbee/crates/rspice-core-netlist/src/netlist/parser/elements.rs#L421) — `consume_passive_unit_word`

## 35. infino-ai/infino

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 3 files read at [`dc4df57c8d9f`](https://github.com/infino-ai/infino/tree/dc4df57c8d9f12bc75fa81f614e20e104e92d842).

- [scripts/readme_charts/generate.py](https://github.com/infino-ai/infino/blob/dc4df57c8d9f12bc75fa81f614e20e104e92d842/scripts/readme_charts/generate.py#L76) — `esc`
- [src/supertable/wal/recovery.rs](https://github.com/infino-ai/infino/blob/dc4df57c8d9f12bc75fa81f614e20e104e92d842/src/supertable/wal/recovery.rs#L73) — `RecoveryReport`
- [src/runtime_bridge.rs](https://github.com/infino-ai/infino/blob/dc4df57c8d9f12bc75fa81f614e20e104e92d842/src/runtime_bridge.rs#L317) — `pool_work_runs_inside_the_span_that_dispatched_it`

## 36. DEFENSE-SEU/FactReview

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`fc5311b8b11e`](https://github.com/DEFENSE-SEU/FactReview/tree/fc5311b8b11efe31edf346be5a404b0435329ab3).

- [src/schemas/partition_analysis.py](https://github.com/DEFENSE-SEU/FactReview/blob/fc5311b8b11efe31edf346be5a404b0435329ab3/src/schemas/partition_analysis.py#L13) — `PartitionAnalysisProposal`
- [tests/test_arxiv_physical_pages.py](https://github.com/DEFENSE-SEU/FactReview/blob/fc5311b8b11efe31edf346be5a404b0435329ab3/tests/test_arxiv_physical_pages.py#L39) — `test_reader_preserves_physical_pdf_page_numbers`
- [src/review/recovery.py](https://github.com/DEFENSE-SEU/FactReview/blob/fc5311b8b11efe31edf346be5a404b0435329ab3/src/review/recovery.py#L42) — `write_recovery_review`
- [scripts/execute_review_runtime_job.py](https://github.com/DEFENSE-SEU/FactReview/blob/fc5311b8b11efe31edf346be5a404b0435329ab3/scripts/execute_review_runtime_job.py#L23) — `parse_args`

## 37. beep-effect/beep-effect

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`21629e9a4398`](https://github.com/beep-effect/beep-effect/tree/21629e9a4398aefff952a48d4f5f6b76c083fafb).

- [packages/tooling/tool/cli/src/commands/Cache/Cache.workflow.ts](https://github.com/beep-effect/beep-effect/blob/21629e9a4398aefff952a48d4f5f6b76c083fafb/packages/tooling/tool/cli/src/commands/Cache/Cache.workflow.ts)

## 38. MicroStrategy/mstrio-py

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`1b978b79b3bd`](https://github.com/MicroStrategy/mstrio-py/tree/1b978b79b3bd883a162047c709f345186129ef16).

- [script-templates/psycopg2_all_actions_template.py](https://github.com/MicroStrategy/mstrio-py/blob/1b978b79b3bd883a162047c709f345186129ef16/script-templates/psycopg2_all_actions_template.py#L37) — `parseDateTimeValue`
- [code_snippets/change_journal_mgmt.py](https://github.com/MicroStrategy/mstrio-py/blob/1b978b79b3bd883a162047c709f345186129ef16/code_snippets/change_journal_mgmt.py)
- [code_snippets/mosaic_model.py](https://github.com/MicroStrategy/mstrio-py/blob/1b978b79b3bd883a162047c709f345186129ef16/code_snippets/mosaic_model.py)
- [mstrio/modeling/metric/dimensionality.py](https://github.com/MicroStrategy/mstrio-py/blob/1b978b79b3bd883a162047c709f345186129ef16/mstrio/modeling/metric/dimensionality.py#L17) — `DimensionalityUnit`

## 39. nikoma/bicdb

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`9b1ca4117efa`](https://github.com/nikoma/bicdb/tree/9b1ca4117efaf9a9bc3e0ab79d326a40a96e42ec).

- [scripts/aggregate-pg18-type-diff.mjs](https://github.com/nikoma/bicdb/blob/9b1ca4117efaf9a9bc3e0ab79d326a40a96e42ec/scripts/aggregate-pg18-type-diff.mjs#L100) — `escapeMarkdown`
- [scripts/pg18-dump-restore.sh](https://github.com/nikoma/bicdb/blob/9b1ca4117efaf9a9bc3e0ab79d326a40a96e42ec/scripts/pg18-dump-restore.sh)
- [scripts/generate-pg18-compatibility-report.mjs](https://github.com/nikoma/bicdb/blob/9b1ca4117efaf9a9bc3e0ab79d326a40a96e42ec/scripts/generate-pg18-compatibility-report.mjs#L353) — `countBy`
- [crates/bicdb-core/src/numeric_key.rs](https://github.com/nikoma/bicdb/blob/9b1ca4117efaf9a9bc3e0ab79d326a40a96e42ec/crates/bicdb-core/src/numeric_key.rs#L8) — `canonical_numeric_parts`

## 40. elliotglazer/k230-rocq

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`a8312f0ca703`](https://github.com/elliotglazer/k230-rocq/tree/a8312f0ca703bc81baac16695a437a7d3788f690).

- [coq/settheory/KDecodeDegenerate.v](https://github.com/elliotglazer/k230-rocq/blob/a8312f0ca703bc81baac16695a437a7d3788f690/coq/settheory/KDecodeDegenerate.v#L64) — `hosting230`
- [classical/coq/PAModel/Arithmetic.v](https://github.com/elliotglazer/k230-rocq/blob/a8312f0ca703bc81baac16695a437a7d3788f690/classical/coq/PAModel/Arithmetic.v)
- [classical/coq/PAModel/Program230RotatedRestore.v](https://github.com/elliotglazer/k230-rocq/blob/a8312f0ca703bc81baac16695a437a7d3788f690/classical/coq/PAModel/Program230RotatedRestore.v#L14) — `p230_rotated_state`
- [coq/settheory/KDecodeBridge.v](https://github.com/elliotglazer/k230-rocq/blob/a8312f0ca703bc81baac16695a437a7d3788f690/coq/settheory/KDecodeBridge.v)

## 41. flintlib/flintxx

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`0be0a5f4da4d`](https://github.com/flintlib/flintxx/tree/0be0a5f4da4dcf475eff00e6adbf5a728fb0153b).

- [src/flintxx/expression.h](https://github.com/flintlib/flintxx/blob/0be0a5f4da4dcf475eff00e6adbf5a728fb0153b/src/flintxx/expression.h#L35) — `evaluation_traits`

## 42. pySRURGS/pySRURGS

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 3 files read at [`0b79fda2a4fa`](https://github.com/pySRURGS/pySRURGS/tree/0b79fda2a4fafe7859369db9071fead992bf6282).

- The generator fills binary-tree positions from configured unary functions, binary functions and terminals. [Source](https://github.com/pySRURGS/pySRURGS/blob/0b79fda2a4fafe7859369db9071fead992bf6282/pySRURGS.py#L744)
- [math_funcs.py](https://github.com/pySRURGS/pySRURGS/blob/0b79fda2a4fafe7859369db9071fead992bf6282/math_funcs.py#L4) — `sympy_Sub`
- [experiments/run_tests_for_time_complexity_assessment.py](https://github.com/pySRURGS/pySRURGS/blob/0b79fda2a4fafe7859369db9071fead992bf6282/experiments/run_tests_for_time_complexity_assessment.py#L12) — `Sh`
- [pySRURGS.py](https://github.com/pySRURGS/pySRURGS/blob/0b79fda2a4fafe7859369db9071fead992bf6282/pySRURGS.py#L66) — `check_validity_suggested_functions`

## 43. MoeeinAali/CE103-CAL

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`f3ca41f6c2c1`](https://github.com/MoeeinAali/CE103-CAL/tree/f3ca41f6c2c13345bda442f69b7f6400f1e2e9d1).

- [Assignments/Lab07-Stored-Program/tests/model.py](https://github.com/MoeeinAali/CE103-CAL/blob/f3ca41f6c2c13345bda442f69b7f6400f1e2e9d1/Assignments/Lab07-Stored-Program/tests/model.py#L94) — `state`

## 44. kkkmail/Berreman

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`ce343587df54`](https://github.com/kkkmail/Berreman/tree/ce343587df542dd649f6bddc5f6e3a22823d5f74).

- [MathNetNumerics/Numerics/Complex32.cs](https://github.com/kkkmail/Berreman/blob/ce343587df542dd649f6bddc5f6e3a22823d5f74/MathNetNumerics/Numerics/Complex32.cs)
- [specs/0048/.manual/tools/build_elev_ledger.py](https://github.com/kkkmail/Berreman/blob/ce343587df542dd649f6bddc5f6e3a22823d5f74/specs/0048/.manual/tools/build_elev_ledger.py#L60) — `norm`
- [MathNetNumerics/Numerics/Combinatorics.cs](https://github.com/kkkmail/Berreman/blob/ce343587df542dd649f6bddc5f6e3a22823d5f74/MathNetNumerics/Numerics/Combinatorics.cs#L41) — `Combinatorics`
- [Elevation/Run-ElevationGate.ps1](https://github.com/kkkmail/Berreman/blob/ce343587df542dd649f6bddc5f6e3a22823d5f74/Elevation/Run-ElevationGate.ps1#L94) — `Write`

## 45. fritzing/eagle2fritzing

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`0334b24b7a88`](https://github.com/fritzing/eagle2fritzing/tree/0334b24b7a88e2aa95b87c0ffa3a9a253459d394).

- [brd2svg/brdapplication.cpp](https://github.com/fritzing/eagle2fritzing/blob/0334b24b7a88e2aa95b87c0ffa3a9a253459d394/brd2svg/brdapplication.cpp)

## 46. FelixKrueger/Bismark

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`b648570707d2`](https://github.com/FelixKrueger/Bismark/tree/b648570707d220f5bbdc9aaad3f35dfbc9e24a72).

- [plans/05292026_bismark-bedgraph/spikes/spike_read_phase_split.rs](https://github.com/FelixKrueger/Bismark/blob/b648570707d220f5bbdc9aaad3f35dfbc9e24a72/plans/05292026_bismark-bedgraph/spikes/spike_read_phase_split.rs#L63) — `pass_parse`
- [plans/06132026_aligner-hisat2-multicore/gate_hisat2_multicore.sh](https://github.com/FelixKrueger/Bismark/blob/b648570707d220f5bbdc9aaad3f35dfbc9e24a72/plans/06132026_aligner-hisat2-multicore/gate_hisat2_multicore.sh)

## 47. Kevin-Liu-01/Claude-of-Tanks

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`baff0f69244e`](https://github.com/Kevin-Liu-01/Claude-of-Tanks/tree/baff0f69244ee690f4f36eb7b0405616509cb0a0).

- [index.html](https://github.com/Kevin-Liu-01/Claude-of-Tanks/blob/baff0f69244ee690f4f36eb7b0405616509cb0a0/index.html#L713) — `retryCountFromUrl`

## 48. marianfoo/ztoad

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`c6f37887f35c`](https://github.com/marianfoo/ztoad/tree/c6f37887f35cb14351562232d286ac8dc5b485dd).

- [scripts/installation-contract.mjs](https://github.com/marianfoo/ztoad/blob/c6f37887f35cb14351562232d286ac8dc5b485dd/scripts/installation-contract.mjs#L37) — `readRequiredFile`

## 49. dancinlab/hexa-lang

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`f40b1132162a`](https://github.com/dancinlab/hexa-lang/tree/f40b1132162adead42249763b0f38666b5d93112).

- [tool/miscompile_zero_gate.sh](https://github.com/dancinlab/hexa-lang/blob/f40b1132162adead42249763b0f38666b5d93112/tool/miscompile_zero_gate.sh)

## 50. potatobeanradio/circuitRF

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`d9a18b5a5324`](https://github.com/potatobeanradio/circuitRF/tree/d9a18b5a5324a3f8c380dfccd83fd4f60567c394).

- [src/Diagnostics/NumericText.cs](https://github.com/potatobeanradio/circuitRF/blob/d9a18b5a5324a3f8c380dfccd83fd4f60567c394/src/Diagnostics/NumericText.cs#L21) — `NumericText`
- [tools/UiSnapshot/Snapshot3D.cs](https://github.com/potatobeanradio/circuitRF/blob/d9a18b5a5324a3f8c380dfccd83fd4f60567c394/tools/UiSnapshot/Snapshot3D.cs)
- [src/Cli/EmModelRun.cs](https://github.com/potatobeanradio/circuitRF/blob/d9a18b5a5324a3f8c380dfccd83fd4f60567c394/src/Cli/EmModelRun.cs)
- [src/Core/Expressions/Parser.cs](https://github.com/potatobeanradio/circuitRF/blob/d9a18b5a5324a3f8c380dfccd83fd4f60567c394/src/Core/Expressions/Parser.cs)

## 51. shisa-ai/hipEngine

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 2 files read at [`7816746f020e`](https://github.com/shisa-ai/hipEngine/tree/7816746f020ea45757b12efa6123bc12ed7ee041).

- [hipengine/llm.py](https://github.com/shisa-ai/hipEngine/blob/7816746f020ea45757b12efa6123bc12ed7ee041/hipengine/llm.py#L105) — `_engine_command_timeout_seconds`
- [hipengine/generation/sampling.py](https://github.com/shisa-ai/hipEngine/blob/7816746f020ea45757b12efa6123bc12ed7ee041/hipengine/generation/sampling.py#L115) — `RowSamplingState`

## 52. Team-Beef-Studios/Doom3Quest

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 3 files read at [`cfb5a20779e4`](https://github.com/Team-Beef-Studios/Doom3Quest/tree/cfb5a20779e4229a375c83e4821a108e1f3c836f).

- [app/src/main/jni/SupportLibs/SDL2/libvorbisidec-1.2.1/synthesis.c](https://github.com/Team-Beef-Studios/Doom3Quest/blob/cfb5a20779e4229a375c83e4821a108e1f3c836f/app/src/main/jni/SupportLibs/SDL2/libvorbisidec-1.2.1/synthesis.c)
- [app/src/main/jni/d3es-multithread-master/neo/cm/CollisionModel_rotate.cpp](https://github.com/Team-Beef-Studios/Doom3Quest/blob/cfb5a20779e4229a375c83e4821a108e1f3c836f/app/src/main/jni/d3es-multithread-master/neo/cm/CollisionModel_rotate.cpp)
- [app/src/main/jni/d3es-multithread-master/neo/cm/CollisionModel.h](https://github.com/Team-Beef-Studios/Doom3Quest/blob/cfb5a20779e4229a375c83e4821a108e1f3c836f/app/src/main/jni/d3es-multithread-master/neo/cm/CollisionModel.h#L38) — `idMaterial`

## 53. zeldaret/tp

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`c8fa8c9e2aab`](https://github.com/zeldaret/tp/tree/c8fa8c9e2aab72cf4e5db0e5d1c84a9ea6ee6eb0).

- [configure.py](https://github.com/zeldaret/tp/blob/c8fa8c9e2aab72cf4e5db0e5d1c84a9ea6ee6eb0/configure.py#L450) — `MWVersion`

## 54. sebasusnik/tatum

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`082123f481c2`](https://github.com/sebasusnik/tatum/tree/082123f481c2deaf8eef187fc11114265dd4b01c).

- [core/src/dsl/lexer.rs](https://github.com/sebasusnik/tatum/blob/082123f481c2deaf8eef187fc11114265dd4b01c/core/src/dsl/lexer.rs#L10) — `Token`

## 55. tldmod/tldmod

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`da9cfdf4f894`](https://github.com/tldmod/tldmod/tree/da9cfdf4f894dcf15643efdea1eb73674379c2f1).

- [ModuleSystem/module_mission_templates_cutscenes.py](https://github.com/tldmod/tldmod/blob/da9cfdf4f894dcf15643efdea1eb73674379c2f1/ModuleSystem/module_mission_templates_cutscenes.py)

## 56. CleverRaven/Cataclysm-DDA

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`f29f6085f585`](https://github.com/CleverRaven/Cataclysm-DDA/tree/f29f6085f585f27f11551179b28bcf1ae53f7ac4).

- [build-scripts/generate-release-notes.js](https://github.com/CleverRaven/Cataclysm-DDA/blob/f29f6085f585f27f11551179b28bcf1ae53f7ac4/build-scripts/generate-release-notes.js#L19) — `format_request_error`
- [src/coordinates.cpp](https://github.com/CleverRaven/Cataclysm-DDA/blob/f29f6085f585f27f11551179b28bcf1ae53f7ac4/src/coordinates.cpp)
- [src/sdl_renderer_recovery.h](https://github.com/CleverRaven/Cataclysm-DDA/blob/f29f6085f585f27f11551179b28bcf1ae53f7ac4/src/sdl_renderer_recovery.h#L59) — `renderer_texture_generations`
- [src/computer_session.h](https://github.com/CleverRaven/Cataclysm-DDA/blob/f29f6085f585f27f11551179b28bcf1ae53f7ac4/src/computer_session.h#L16) — `computer_session`

## 57. SanTertrust/mgmp

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`bcd9985bcf7b`](https://github.com/SanTertrust/mgmp/tree/bcd9985bcf7b388df1dd03006cd66fc944d91015).

- [src/session/mgmp_split.h](https://github.com/SanTertrust/mgmp/blob/bcd9985bcf7b388df1dd03006cd66fc944d91015/src/session/mgmp_split.h#L42) — `SplitRange`
- [src/session/mgmp_session.cpp](https://github.com/SanTertrust/mgmp/blob/bcd9985bcf7b388df1dd03006cd66fc944d91015/src/session/mgmp_session.cpp#L38) — `State`
- [tools/save_snapshot.ps1](https://github.com/SanTertrust/mgmp/blob/bcd9985bcf7b388df1dd03006cd66fc944d91015/tools/save_snapshot.ps1#L31) — `Assert`
- [src/determinism/mgmp_turnaction.cpp](https://github.com/SanTertrust/mgmp/blob/bcd9985bcf7b388df1dd03006cd66fc944d91015/src/determinism/mgmp_turnaction.cpp)

## 58. MNiMORPH/GRLP

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 3 files read at [`8eced817dc13`](https://github.com/MNiMORPH/GRLP/tree/8eced817dc139154b873b6df181945749350706a).

- [tests/test_single_segment_physics.py](https://github.com/MNiMORPH/GRLP/blob/8eced817dc139154b873b6df181945749350706a/tests/test_single_segment_physics.py#L12) — `_base`
- [examples/deprecated/ComplexResponse_5_segments.py](https://github.com/MNiMORPH/GRLP/blob/8eced817dc139154b873b6df181945749350706a/examples/deprecated/ComplexResponse_5_segments.py#L67) — `i_empty`
- [examples/deprecated/runtime_test.py](https://github.com/MNiMORPH/GRLP/blob/8eced817dc139154b873b6df181945749350706a/examples/deprecated/runtime_test.py)

## 59. nirholas/three.ws

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 2 files read at [`8b19b56818f4`](https://github.com/nirholas/three.ws/tree/8b19b56818f42ec3f3c5b30f161f9863801259c9).

- The provider reads an environment URL for a dense face-reconstruction worker. [Source](https://github.com/nirholas/three.ws/blob/8b19b56818f42ec3f3c5b30f161f9863801259c9/api/_providers/gcp.js#L756)
- [api/_providers/gcp.js](https://github.com/nirholas/three.ws/blob/8b19b56818f42ec3f3c5b30f161f9863801259c9/api/_providers/gcp.js#L71) — `readEnv`
- [src/game/coin-records.js](https://github.com/nirholas/three.ws/blob/8b19b56818f42ec3f3c5b30f161f9863801259c9/src/game/coin-records.js#L16) — `mapCoins`

## 60. events555/sdim

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`8fbacdea6281`](https://github.com/events555/sdim/tree/8fbacdea6281e5dff9f5d558e035e6b6b47d5987).

- [sdim/gatedata.py](https://github.com/events555/sdim/blob/8fbacdea6281e5dff9f5d558e035e6b6b47d5987/sdim/gatedata.py#L7) — `Gate`
- [tests/test_large_dimension.py](https://github.com/events555/sdim/blob/8fbacdea6281e5dff9f5d558e035e6b6b47d5987/tests/test_large_dimension.py#L60) — `test_pauli_powers_match_repeated_gates`

## 61. NyxFoundation/speca

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`d17389370f45`](https://github.com/NyxFoundation/speca/tree/d17389370f45e956efb2027d4ac65ce1a70f1e0d).

- [benchmarks/rq1/generate_report.py](https://github.com/NyxFoundation/speca/blob/d17389370f45e956efb2027d4ac65ce1a70f1e0d/benchmarks/rq1/generate_report.py#L21) — `load_json`
- [cli/test/ask.multiturn.test.ts](https://github.com/NyxFoundation/speca/blob/d17389370f45e956efb2027d4ac65ce1a70f1e0d/cli/test/ask.multiturn.test.ts#L45) — `SpawnCall`
- [scripts/orchestrator/event_models.py](https://github.com/NyxFoundation/speca/blob/d17389370f45e956efb2027d4ac65ce1a70f1e0d/scripts/orchestrator/event_models.py#L20) — `_EventBase`
- [scripts/orchestrator/archiver.py](https://github.com/NyxFoundation/speca/blob/d17389370f45e956efb2027d4ac65ce1a70f1e0d/scripts/orchestrator/archiver.py#L37) — `Archiver`

## 62. Doragd/Algorithm

**Earlier listing.** Included in the saved repository inventory. The original file-level hit was unavailable in the records used here.

Recursive file inventory. 1 file read at [`403c55a79a50`](https://github.com/Doragd/Algorithm/tree/403c55a79a5076ddc2ed75d33eba5e90cfa3f23a).

- [mdcal.py](https://github.com/Doragd/Algorithm/blob/403c55a79a5076ddc2ed75d33eba5e90cfa3f23a/mdcal.py#L7) — `create_calendar`

## 63. l3utterfly/layla-sdk

**Earlier listing.** Named report target. Earlier comparison examined the SDK engine-selection interface and host bridge.

Recursive file inventory. 7 files read at [`f759d1e4a1a9`](https://github.com/l3utterfly/layla-sdk/tree/f759d1e4a1a94326c9180f009ee0320e84e304a0).

- The bridge sends JSON to the Android host. These files cover the sending side. [Source](https://github.com/l3utterfly/layla-sdk/blob/f759d1e4a1a94326c9180f009ee0320e84e304a0/src/internal/bridge.ts#L288)
- The chat client exposes a host engine-selection request. [Source](https://github.com/l3utterfly/layla-sdk/blob/f759d1e4a1a94326c9180f009ee0320e84e304a0/src/resources/chat/index.ts#L248)
- [src/interface.ts](https://github.com/l3utterfly/layla-sdk/blob/f759d1e4a1a94326c9180f009ee0320e84e304a0/src/interface.ts)
- [src/internal/bridge.ts](https://github.com/l3utterfly/layla-sdk/blob/f759d1e4a1a94326c9180f009ee0320e84e304a0/src/internal/bridge.ts#L49) — `BridgeSink`
- [src/resources/chat/index.ts](https://github.com/l3utterfly/layla-sdk/blob/f759d1e4a1a94326c9180f009ee0320e84e304a0/src/resources/chat/index.ts#L55) — `warnIgnored`
- [package.json](https://github.com/l3utterfly/layla-sdk/blob/f759d1e4a1a94326c9180f009ee0320e84e304a0/package.json)
- [typetests/video-generation.ts](https://github.com/l3utterfly/layla-sdk/blob/f759d1e4a1a94326c9180f009ee0320e84e304a0/typetests/video-generation.ts)
- [examples/vrm/src/exportArchive.ts](https://github.com/l3utterfly/layla-sdk/blob/f759d1e4a1a94326c9180f009ee0320e84e304a0/examples/vrm/src/exportArchive.ts#L203) — `buildVrmExportArchive`
- [src/protocol.ts](https://github.com/l3utterfly/layla-sdk/blob/f759d1e4a1a94326c9180f009ee0320e84e304a0/src/protocol.ts#L262) — `LaylaApiGenerateImage`

## 64. liangzhao2048/Securely-Realizing-Output-Privacy-in-MPC-using-Differential-Privacy

**Earlier listing.** Earlier zero-gate, zero-function, roles and splitter search group. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`e6ec9b7f1729`](https://github.com/liangzhao2048/Securely-Realizing-Output-Privacy-in-MPC-using-Differential-Privacy/tree/e6ec9b7f1729ff84a9b0d47570e20c1c3d18d801).

- [README.md](https://github.com/liangzhao2048/Securely-Realizing-Output-Privacy-in-MPC-using-Differential-Privacy/blob/e6ec9b7f1729ff84a9b0d47570e20c1c3d18d801/README.md)

## 65. Doragd/Algorithm-Practice-in-Industry

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`6b231136dc29`](https://github.com/Doragd/Algorithm-Practice-in-Industry/tree/6b231136dc2960ff24b8d950cd7c6eb9e43e3a41).

- [paperBotV2/arxiv_daily/generate_arxiv_html.py](https://github.com/Doragd/Algorithm-Practice-in-Industry/blob/6b231136dc2960ff24b8d950cd7c6eb9e43e3a41/paperBotV2/arxiv_daily/generate_arxiv_html.py#L168) — `load_paper_data`
- [paperBotV2/arxiv_daily/check_recovery_needed.py](https://github.com/Doragd/Algorithm-Practice-in-Industry/blob/6b231136dc2960ff24b8d950cd7c6eb9e43e3a41/paperBotV2/arxiv_daily/check_recovery_needed.py#L6) — `main`

## 66. francescopace/espectre

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`3edc7bdb4262`](https://github.com/francescopace/espectre/tree/3edc7bdb4262e01b868c3d589fea59cfd0e8f555).

- [src/cpp/runtime/counter_helpers.h](https://github.com/francescopace/espectre/blob/3edc7bdb4262e01b868c3d589fea59cfd0e8f555/src/cpp/runtime/counter_helpers.h)
- [tools/train_ml_model.py](https://github.com/francescopace/espectre/blob/3edc7bdb4262e01b868c3d589fea59cfd0e8f555/tools/train_ml_model.py#L135) — `main`
- [tools/lib/temporal_replay.py](https://github.com/francescopace/espectre/blob/3edc7bdb4262e01b868c3d589fea59cfd0e8f555/tools/lib/temporal_replay.py#L28) — `TemporalReplayController`
- [tools/generate_performance_report.py](https://github.com/francescopace/espectre/blob/3edc7bdb4262e01b868c3d589fea59cfd0e8f555/tools/generate_performance_report.py#L111) — `_replay_input_paths`

## 67. inbrainfun/inbrain

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`5231990fa7b1`](https://github.com/inbrainfun/inbrain/tree/5231990fa7b13ab348cf1e03c84dad16aa5614b1).

- [src/core/search/return-policy.ts](https://github.com/inbrainfun/inbrain/blob/5231990fa7b13ab348cf1e03c84dad16aa5614b1/src/core/search/return-policy.ts#L27) — `AdaptiveReturnConfig`
- [scripts/generate-gbrain-base.ts](https://github.com/inbrainfun/inbrain/blob/5231990fa7b13ab348cf1e03c84dad16aa5614b1/scripts/generate-gbrain-base.ts#L44) — `fail`
- [scripts/build-pglite-snapshot.ts](https://github.com/inbrainfun/inbrain/blob/5231990fa7b13ab348cf1e03c84dad16aa5614b1/scripts/build-pglite-snapshot.ts#L29) — `computeSchemaHash`
- [scripts/check-gateway-routed-no-direct-anthropic.sh](https://github.com/inbrainfun/inbrain/blob/5231990fa7b13ab348cf1e03c84dad16aa5614b1/scripts/check-gateway-routed-no-direct-anthropic.sh)

## 68. Vu1nT0tal/yarb

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`77946c0c0cb3`](https://github.com/Vu1nT0tal/yarb/tree/77946c0c0cb30534e6220857aff94be8aadb485c).

- [bot.py](https://github.com/Vu1nT0tal/yarb/blob/77946c0c0cb30534e6220857aff94be8aadb485c/bot.py#L31) — `parse_results`

## 69. ysrc/xunfeng

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`40d40ecf5591`](https://github.com/ysrc/xunfeng/tree/40d40ecf55910019b8b904ef70ae1eebb6b6d26f).

- [views/templates/analysis.html](https://github.com/ysrc/xunfeng/blob/40d40ecf55910019b8b904ef70ae1eebb6b6d26f/views/templates/analysis.html)
- [views/static/js/jquery.counterup.min.js](https://github.com/ysrc/xunfeng/blob/40d40ecf55910019b8b904ef70ae1eebb6b6d26f/views/static/js/jquery.counterup.min.js)

## 70. microsoft/model-mondays

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`e7864cc28118`](https://github.com/microsoft/model-mondays/tree/e7864cc28118c9cde07cd43559d226138050c48b).

- [labs/microsoft-foundry/foundry-agents-2026-02/07_multi_tool_agent.py](https://github.com/microsoft/model-mondays/blob/e7864cc28118c9cde07cd43559d226138050c48b/labs/microsoft-foundry/foundry-agents-2026-02/07_multi_tool_agent.py#L20) — `book_flight`

## 71. zakky8/llm-jailbreak-taxonomy

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`c3c0f1178db8`](https://github.com/zakky8/llm-jailbreak-taxonomy/tree/c3c0f1178db87831660560e7bc448f7ceac29aa4).

- [scripts/generate_figures.py](https://github.com/zakky8/llm-jailbreak-taxonomy/blob/c3c0f1178db87831660560e7bc448f7ceac29aa4/scripts/generate_figures.py#L52) — `load_csv`

## 72. Invicara/Twinit-App-Template-Asset-Intelligence

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`d7483b5940bd`](https://github.com/Invicara/Twinit-App-Template-Asset-Intelligence/tree/d7483b5940bd33eab129e9b45275e697a90c6195).

- [setup/_email templates/inviteReminderTemplate.html](https://github.com/Invicara/Twinit-App-Template-Asset-Intelligence/blob/d7483b5940bd33eab129e9b45275e697a90c6195/setup/_email%20templates/inviteReminderTemplate.html)
- [app/ipaCore/contexts/ModelContext.js](https://github.com/Invicara/Twinit-App-Template-Asset-Intelligence/blob/d7483b5940bd33eab129e9b45275e697a90c6195/app/ipaCore/contexts/ModelContext.js)

## 73. schirmermischa/THELI

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 3 files read at [`02fe4894d19b`](https://github.com/schirmermischa/THELI/tree/02fe4894d19b8062b71b8ea14b2df22b9ea54474).

- [src/tools/fileprogresscounter.cc](https://github.com/schirmermischa/THELI/blob/02fe4894d19b8062b71b8ea14b2df22b9ea54474/src/tools/fileprogresscounter.cc)
- [src/datamodel/datamodel.cc](https://github.com/schirmermischa/THELI/blob/02fe4894d19b8062b71b8ea14b2df22b9ea54474/src/datamodel/datamodel.cc)
- [src/myimage/segmentation.cc](https://github.com/schirmermischa/THELI/blob/02fe4894d19b8062b71b8ea14b2df22b9ea54474/src/myimage/segmentation.cc)

## 74. gmh5225/awesome-game-security

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`13add2a46115`](https://github.com/gmh5225/awesome-game-security/tree/13add2a46115c92594e1042e8fe2685530612f72).

- [wiki/log.md](https://github.com/gmh5225/awesome-game-security/blob/13add2a46115c92594e1042e8fe2685530612f72/wiki/log.md)

## 75. Physics-Dude/Phys-Index-EyetrackVR-HW

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`3247b7c34ed4`](https://github.com/Physics-Dude/Phys-Index-EyetrackVR-HW/tree/3247b7c34ed4b317544c800d52a36f1bf3ee9fcf).

- The README is an eye-tracker hardware build guide. [Source](https://github.com/Physics-Dude/Phys-Index-EyetrackVR-HW/blob/3247b7c34ed4b317544c800d52a36f1bf3ee9fcf/README.md#L1)
- [README.md](https://github.com/Physics-Dude/Phys-Index-EyetrackVR-HW/blob/3247b7c34ed4b317544c800d52a36f1bf3ee9fcf/README.md)

## 76. pikvm/pikvm

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`b8e28d7a75ec`](https://github.com/pikvm/pikvm/tree/b8e28d7a75ec6a28d0b2e2dc59bcb5c626453bd2).

- [docs/_assets/add_paragraphs.js](https://github.com/pikvm/pikvm/blob/b8e28d7a75ec6a28d0b2e2dc59bcb5c626453bd2/docs/_assets/add_paragraphs.js)

## 77. vatterspun/cubicexplorer

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 3 files read at [`8d3f31c3fc0e`](https://github.com/vatterspun/cubicexplorer/tree/8d3f31c3fc0e9065c1f83d2cf6ce904082904541).

- [Source/CE_ArchiveTree.pas](https://github.com/vatterspun/cubicexplorer/blob/8d3f31c3fc0e9065c1f83d2cf6ce904082904541/Source/CE_ArchiveTree.pas#L68) — `SetCheckBoxSelection`
- [Source/CE_Sessions.pas](https://github.com/vatterspun/cubicexplorer/blob/8d3f31c3fc0e9065c1f83d2cf6ce904082904541/Source/CE_Sessions.pas#L51) — `SetAutoSave`
- [Components/fcl-xml/URIParser.pas](https://github.com/vatterspun/cubicexplorer/blob/8d3f31c3fc0e9065c1f83d2cf6ce904082904541/Components/fcl-xml/URIParser.pas#L35) — `ParseURI`

## 78. yeager/firestaff

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`4d3da201b0f3`](https://github.com/yeager/firestaff/tree/4d3da201b0f3d211c107d9225a1f2291a2cf9f3d).

- [README.md](https://github.com/yeager/firestaff/blob/4d3da201b0f3d211c107d9225a1f2291a2cf9f3d/README.md)

## 79. chcaru/strehl

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`c149e52834fc`](https://github.com/chcaru/strehl/tree/c149e52834fc1c86c2af0fe022713c39fa25f33c).

- [README.md](https://github.com/chcaru/strehl/blob/c149e52834fc1c86c2af0fe022713c39fa25f33c/README.md)

## 80. D2KLab/entity2rec

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`380c1599ea58`](https://github.com/D2KLab/entity2rec/tree/380c1599ea5825bbb650c248f25bf42385b619bc).

- [entity2rec/evaluator.py](https://github.com/D2KLab/entity2rec/blob/380c1599ea5825bbb650c248f25bf42385b619bc/entity2rec/evaluator.py#L15) — `parse_line`

## 81. epam/Indigo

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`f50fdb74c4e9`](https://github.com/epam/Indigo/tree/f50fdb74c4e95337ab002c8f4b5006a100032ed7).

- [core/indigo-core/molecule/molecule_neighbourhood_counters.h](https://github.com/epam/Indigo/blob/f50fdb74c4e95337ab002c8f4b5006a100032ed7/core/indigo-core/molecule/molecule_neighbourhood_counters.h#L31) — `MoleculeAtomNeighbourhoodCounters`
- [third_party/cairo/src/cairo-surface-snapshot-inline.h](https://github.com/epam/Indigo/blob/f50fdb74c4e95337ab002c8f4b5006a100032ed7/third_party/cairo/src/cairo-surface-snapshot-inline.h)
- [core/indigo-core/graph/edge_subgraph_enumerator.h](https://github.com/epam/Indigo/blob/f50fdb74c4e95337ab002c8f4b5006a100032ed7/core/indigo-core/graph/edge_subgraph_enumerator.h#L28) — `EdgeSubgraphEnumerator`
- [api/cpp/src/IndigoSession.cpp](https://github.com/epam/Indigo/blob/f50fdb74c4e95337ab002c8f4b5006a100032ed7/api/cpp/src/IndigoSession.cpp)

## 82. NousResearch/hermes-agent

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 4 files read at [`a9ff9799e273`](https://github.com/NousResearch/hermes-agent/tree/a9ff9799e273f525b82718cdc69fdec71b1dca5a).

- [hermes_state_mutation_binding.py](https://github.com/NousResearch/hermes-agent/blob/a9ff9799e273f525b82718cdc69fdec71b1dca5a/hermes_state_mutation_binding.py#L8) — `_history_row`
- [hermes_state_gateway.py](https://github.com/NousResearch/hermes-agent/blob/a9ff9799e273f525b82718cdc69fdec71b1dca5a/hermes_state_gateway.py#L177) — `SessionGatewayMixin`
- [hermes_state_repair.py](https://github.com/NousResearch/hermes-agent/blob/a9ff9799e273f525b82718cdc69fdec71b1dca5a/hermes_state_repair.py#L320) — `_repair_ledger_path`
- [hermes_state_local_migration.py](https://github.com/NousResearch/hermes-agent/blob/a9ff9799e273f525b82718cdc69fdec71b1dca5a/hermes_state_local_migration.py#L67) — `legacy_account_label`

## 83. melgarafael/DeskcommCRM

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`9fa6e0016a12`](https://github.com/melgarafael/DeskcommCRM/tree/9fa6e0016a12a78f9ad792f49c24bec122ec26ca).

- [scripts/observar-escalacao-turno-real.ts](https://github.com/melgarafael/DeskcommCRM/blob/9fa6e0016a12a78f9ad792f49c24bec122ec26ca/scripts/observar-escalacao-turno-real.ts#L66) — `main`
- [scripts/spike-send-template.ts](https://github.com/melgarafael/DeskcommCRM/blob/9fa6e0016a12a78f9ad792f49c24bec122ec26ca/scripts/spike-send-template.ts#L24) — `env`
- [hostgator-setup-kit/restore.sh](https://github.com/melgarafael/DeskcommCRM/blob/9fa6e0016a12a78f9ad792f49c24bec122ec26ca/hostgator-setup-kit/restore.sh)
- [hostgator-setup-kit/_runtime.sh](https://github.com/melgarafael/DeskcommCRM/blob/9fa6e0016a12a78f9ad792f49c24bec122ec26ca/hostgator-setup-kit/_runtime.sh)

## 84. thalena-lima/deskcomm

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`d9b1cbe6caef`](https://github.com/thalena-lima/deskcomm/tree/d9b1cbe6caeff751e8e6fb3c3a3f5be17a9bf9b2).

- [scripts/spike-send-template.ts](https://github.com/thalena-lima/deskcomm/blob/d9b1cbe6caeff751e8e6fb3c3a3f5be17a9bf9b2/scripts/spike-send-template.ts#L24) — `env`
- [hostgator-setup-kit/restore.sh](https://github.com/thalena-lima/deskcomm/blob/d9b1cbe6caeff751e8e6fb3c3a3f5be17a9bf9b2/hostgator-setup-kit/restore.sh)
- [scripts/observar-escalacao-turno-real.ts](https://github.com/thalena-lima/deskcomm/blob/d9b1cbe6caeff751e8e6fb3c3a3f5be17a9bf9b2/scripts/observar-escalacao-turno-real.ts#L66) — `main`
- [hostgator-setup-kit/agent.sh](https://github.com/thalena-lima/deskcomm/blob/d9b1cbe6caeff751e8e6fb3c3a3f5be17a9bf9b2/hostgator-setup-kit/agent.sh)

## 85. SauersML/group-approximation

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`b4cbab68177c`](https://github.com/SauersML/group-approximation/tree/b4cbab68177c23556f0db49f8a45a431729f6e23).

- [README.md](https://github.com/SauersML/group-approximation/blob/b4cbab68177c23556f0db49f8a45a431729f6e23/README.md)

## 86. freebsd/freebsd-ports

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`19da356ecbf9`](https://github.com/freebsd/freebsd-ports/tree/19da356ecbf9cac250134969b6cfc6ce96be1c3d).

- [README](https://github.com/freebsd/freebsd-ports/blob/19da356ecbf9cac250134969b6cfc6ce96be1c3d/README)

## 87. DragonFlyBSD/DPorts

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`e2f31ebea3a0`](https://github.com/DragonFlyBSD/DPorts/tree/e2f31ebea3a06041c3c693a21703388f71fe19de).

- [README](https://github.com/DragonFlyBSD/DPorts/blob/e2f31ebea3a06041c3c693a21703388f71fe19de/README)

## 88. freebsd/freebsd-ports-gnome

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`404a8a3dcfe4`](https://github.com/freebsd/freebsd-ports-gnome/tree/404a8a3dcfe44008a77681798d15e6d43285f73a).

- [README](https://github.com/freebsd/freebsd-ports-gnome/blob/404a8a3dcfe44008a77681798d15e6d43285f73a/README)

## 89. freenas/iocage-ports

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`0491a2502fef`](https://github.com/freenas/iocage-ports/tree/0491a2502fefc0b52a94b9080e86fe2f242c2942).

- [README](https://github.com/freenas/iocage-ports/blob/0491a2502fefc0b52a94b9080e86fe2f242c2942/README)

## 90. cadets/freebsd-ports

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`7e3bd29b1f77`](https://github.com/cadets/freebsd-ports/tree/7e3bd29b1f7702cbf2a4686eeeb339363b949621).

- [README](https://github.com/cadets/freebsd-ports/blob/7e3bd29b1f7702cbf2a4686eeeb339363b949621/README)

## 91. rand/lift-sys

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`825be9b7a96b`](https://github.com/rand/lift-sys/tree/825be9b7a96b3b1f1c4f8e3b44a5d438b3831d6c).

- [experiments/poc_xgrammar_ir.py](https://github.com/rand/lift-sys/blob/825be9b7a96b3b1f1c4f8e3b44a5d438b3831d6c/experiments/poc_xgrammar_ir.py#L155) — `validate_ir_schema`
- [debug/test_return_fix.py](https://github.com/rand/lift-sys/blob/825be9b7a96b3b1f1c4f8e3b44a5d438b3831d6c/debug/test_return_fix.py#L8) — `test_return_statement_fix`
- [lift_sys/analysis/agent_advisor.py](https://github.com/rand/lift-sys/blob/825be9b7a96b3b1f1c4f8e3b44a5d438b3831d6c/lift_sys/analysis/agent_advisor.py#L87) — `AgentAdvisor`
- [migrations/run_all_migrations.sh](https://github.com/rand/lift-sys/blob/825be9b7a96b3b1f1c4f8e3b44a5d438b3831d6c/migrations/run_all_migrations.sh)

## 92. murr2k/ADIN2111

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 2 files read at [`1307742f3846`](https://github.com/murr2k/ADIN2111/tree/1307742f38467fbfeb4f2fc68ed0f965c1d222af).

- [prove-tx-counters.sh](https://github.com/murr2k/ADIN2111/blob/1307742f38467fbfeb4f2fc68ed0f965c1d222af/prove-tx-counters.sh)
- [ci-gates-final.sh](https://github.com/murr2k/ADIN2111/blob/1307742f38467fbfeb4f2fc68ed0f965c1d222af/ci-gates-final.sh)

## 93. bueler/mcd-extended

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`38b970a809b2`](https://github.com/bueler/mcd-extended/tree/38b970a809b24d571f50c391af532943d6762fff).

- [old-c/nmcd.c](https://github.com/bueler/mcd-extended/blob/38b970a809b24d571f50c391af532943d6762fff/old-c/nmcd.c)

## 94. cool-japan/voirs

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`d7e3eb742a13`](https://github.com/cool-japan/voirs/tree/d7e3eb742a13025972eac660520b7ae6543d913b).

- [tools/example_generator.py](https://github.com/cool-japan/voirs/blob/d7e3eb742a13025972eac660520b7ae6543d913b/tools/example_generator.py#L159) — `load_config`
- [crates/voirs-feedback/src/recovery.rs](https://github.com/cool-japan/voirs/blob/d7e3eb742a13025972eac660520b7ae6543d913b/crates/voirs-feedback/src/recovery.rs#L15) — `RecoveryManager`
- [crates/voirs-evaluation/src/multi_turn_dialogue.rs](https://github.com/cool-japan/voirs/blob/d7e3eb742a13025972eac660520b7ae6543d913b/crates/voirs-evaluation/src/multi_turn_dialogue.rs#L56) — `Turn`
- [crates/voirs-acoustic/src/model_warmup.rs](https://github.com/cool-japan/voirs/blob/d7e3eb742a13025972eac660520b7ae6543d913b/crates/voirs-acoustic/src/model_warmup.rs#L269) — `PhrasePreloader`

## 95. oRKLLM/ork-driver

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`51cc4d586221`](https://github.com/oRKLLM/ork-driver/tree/51cc4d5862213e330edfa617b1d645cc5fe457cc).

- [tools/slice_replay.c](https://github.com/oRKLLM/ork-driver/blob/51cc4d5862213e330edfa617b1d645cc5fe457cc/tools/slice_replay.c#L32) — `buf`
- [tools/ksplit_accum_probe.c](https://github.com/oRKLLM/ork-driver/blob/51cc4d5862213e330edfa617b1d645cc5fe457cc/tools/ksplit_accum_probe.c)
- [tools/f16_gate_acc.c](https://github.com/oRKLLM/ork-driver/blob/51cc4d5862213e330edfa617b1d645cc5fe457cc/tools/f16_gate_acc.c)
- [tools/bench_two_turn.sh](https://github.com/oRKLLM/ork-driver/blob/51cc4d5862213e330edfa617b1d645cc5fe457cc/tools/bench_two_turn.sh)

## 96. Raku/examples

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`3fac5104f50d`](https://github.com/Raku/examples/tree/3fac5104f50d5407fcaac93289d9766c8ee9dd41).

- [categories/best-of-rosettacode/create-a-two-dimensional-array-at-runtime.raku](https://github.com/Raku/examples/blob/3fac5104f50d5407fcaac93289d9766c8ee9dd41/categories/best-of-rosettacode/create-a-two-dimensional-array-at-runtime.raku)
- [doc/example-template.pl](https://github.com/Raku/examples/blob/3fac5104f50d5407fcaac93289d9766c8ee9dd41/doc/example-template.pl)

## 97. RetroBSD/retrobsd

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`e7a6580d755f`](https://github.com/RetroBSD/retrobsd/tree/e7a6580d755f2fa9675ac1313cad097dae8ffea0).

- [src/cmd/ar/archive.c](https://github.com/RetroBSD/retrobsd/blob/e7a6580d755f2fa9675ac1313cad097dae8ffea0/src/cmd/ar/archive.c#L144) — `ar_hdr`
- [src/libc/runtime/comparedf2.c](https://github.com/RetroBSD/retrobsd/blob/e7a6580d755f2fa9675ac1313cad097dae8ffea0/src/libc/runtime/comparedf2.c#L42) — `LE_RESULT`
- [src/games/arithmetic.c](https://github.com/RetroBSD/retrobsd/blob/e7a6580d755f2fa9675ac1313cad097dae8ffea0/src/games/arithmetic.c)
- [src/cmd/lccom/symbolic.c](https://github.com/RetroBSD/retrobsd/blob/e7a6580d755f2fa9675ac1313cad097dae8ffea0/src/cmd/lccom/symbolic.c)

## 98. sergev/LiteBSD

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`25b8a3ff7ad2`](https://github.com/sergev/LiteBSD/tree/25b8a3ff7ad21b426214964eb91786f63e34e5a4).

- [bin/ash/parser.c](https://github.com/sergev/LiteBSD/blob/25b8a3ff7ad21b426214964eb91786f63e34e5a4/bin/ash/parser.c#L73) — `heredoc`
- [games/arithmetic/arithmetic.c](https://github.com/sergev/LiteBSD/blob/25b8a3ff7ad21b426214964eb91786f63e34e5a4/games/arithmetic/arithmetic.c#L278) — `penalty`
- [include/archive.h](https://github.com/sergev/LiteBSD/blob/25b8a3ff7ad21b426214964eb91786f63e34e5a4/include/archive.h#L111) — `archive`
- [old/dbx/runtime.iris.c](https://github.com/sergev/LiteBSD/blob/25b8a3ff7ad21b426214964eb91786f63e34e5a4/old/dbx/runtime.iris.c#L65) — `Frame`

## 99. Lyndir/MasterPassword

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`c38f713f059f`](https://github.com/Lyndir/MasterPassword/tree/c38f713f059f8cdd091402e3fffb294113216509).

- [platform-independent/java/algorithm/src/main/java/com/lyndir/masterpassword/MPTemplateCharacterClass.java](https://github.com/Lyndir/MasterPassword/blob/c38f713f059f8cdd091402e3fffb294113216509/platform-independent/java/algorithm/src/main/java/com/lyndir/masterpassword/MPTemplateCharacterClass.java#L31) — `MPTemplateCharacterClass`
- [platform-darwin/Source/MPAppDelegate_InApp.m](https://github.com/Lyndir/MasterPassword/blob/c38f713f059f8cdd091402e3fffb294113216509/platform-darwin/Source/MPAppDelegate_InApp.m)

## 100. THUDM/DeepDive

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`9c94da4cb505`](https://github.com/THUDM/DeepDive/tree/9c94da4cb505be9d2229f804b92f11205ef7aca4).

- [training/slime/examples/geo3k_vlm_multi_turn/run_geo3k_vlm_multi_turn.py](https://github.com/THUDM/DeepDive/blob/9c94da4cb505be9d2229f804b92f11205ef7aca4/training/slime/examples/geo3k_vlm_multi_turn/run_geo3k_vlm_multi_turn.py#L24) — `get_megatron_model_type`
- [training/slime/slime/utils/routing_replay.py](https://github.com/THUDM/DeepDive/blob/9c94da4cb505be9d2229f804b92f11205ef7aca4/training/slime/slime/utils/routing_replay.py#L8) — `set_routing_replay`
- [training/slime/tools/convert_torch_dist_to_hf_bridge.py](https://github.com/THUDM/DeepDive/blob/9c94da4cb505be9d2229f804b92f11205ef7aca4/training/slime/tools/convert_torch_dist_to_hf_bridge.py#L16) — `_patched_load_model_config`
- [qa_synthetic/generate_qa.py](https://github.com/THUDM/DeepDive/blob/9c94da4cb505be9d2229f804b92f11205ef7aca4/qa_synthetic/generate_qa.py#L66) — `parse_jsonl_ids`

## 101. leoncool/healthlib

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 3 files read at [`87afd98c0d5d`](https://github.com/leoncool/healthlib/tree/87afd98c0d5df28bd8e7d5726cb7723b439d3701).

- [src/server/exception/JsonValidReturn.java](https://github.com/leoncool/healthlib/blob/87afd98c0d5df28bd8e7d5726cb7723b439d3701/src/server/exception/JsonValidReturn.java#L12) — `JsonValidReturn`
- [src/health/database/DAO/DeviceTemplateDAO.java](https://github.com/leoncool/healthlib/blob/87afd98c0d5df28bd8e7d5726cb7723b439d3701/src/health/database/DAO/DeviceTemplateDAO.java#L26) — `DeviceTemplateDAO`
- [src/health/database/models/as/AnalysisModel.java](https://github.com/leoncool/healthlib/blob/87afd98c0d5df28bd8e7d5726cb7723b439d3701/src/health/database/models/as/AnalysisModel.java#L18) — `AnalysisModel`

## 102. n64decomp/mk64

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`58cfcb022e10`](https://github.com/n64decomp/mk64/tree/58cfcb022e10f83bc3b889d7e97508cae6837098).

- [src/os/guRotateF.c](https://github.com/n64decomp/mk64/blob/58cfcb022e10f83bc3b889d7e97508cae6837098/src/os/guRotateF.c)
- [include/segments.h](https://github.com/n64decomp/mk64/blob/58cfcb022e10f83bc3b889d7e97508cae6837098/include/segments.h)
- [src/replays.c](https://github.com/n64decomp/mk64/blob/58cfcb022e10f83bc3b889d7e97508cae6837098/src/replays.c)
- [courses/all_course_model.h](https://github.com/n64decomp/mk64/blob/58cfcb022e10f83bc3b889d7e97508cae6837098/courses/all_course_model.h)

## 103. breck7/60k

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`92e531222661`](https://github.com/breck7/60k/tree/92e531222661445b09b0e8cb5ae5ee65cd15fdf3).

- The sampled file contains title data. [Source](https://github.com/breck7/60k/blob/92e531222661445b09b0e8cb5ae5ee65cd15fdf3/-30-.title#L1)
- [-30-.title](https://github.com/breck7/60k/blob/92e531222661445b09b0e8cb5ae5ee65cd15fdf3/-30-.title)

## 104. bnnm/wwiser-utils

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`7c3e8ba35743`](https://github.com/bnnm/wwiser-utils/tree/7c3e8ba357433db36537a69b0e9da03525675f3b).

- [words/words.py](https://github.com/bnnm/wwiser-utils/blob/7c3e8ba357433db36537a69b0e9da03525675f3b/words/words.py#L386) — `WordsLoader`

## 105. patricksmill/sml2-rs

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 4 files read at [`f89e3c86449f`](https://github.com/patricksmill/sml2-rs/tree/f89e3c86449f85748e405df3495f13983b4d3b82).

- [tools/replay_gate.py](https://github.com/patricksmill/sml2-rs/blob/f89e3c86449f85748e405df3495f13983b4d3b82/tools/replay_gate.py#L25) — `validate`
- [crates/sml2-core/src/objects/enemies/turning_crawler.rs](https://github.com/patricksmill/sml2-rs/blob/f89e3c86449f85748e405df3495f13983b4d3b82/crates/sml2-core/src/objects/enemies/turning_crawler.rs)
- [crates/sml2-core/src/objects/enemies/splitter.rs](https://github.com/patricksmill/sml2-rs/blob/f89e3c86449f85748e405df3495f13983b4d3b82/crates/sml2-core/src/objects/enemies/splitter.rs#L37) — `probe_ground`
- [tools/dispatch_prompt.py](https://github.com/patricksmill/sml2-rs/blob/f89e3c86449f85748e405df3495f13983b4d3b82/tools/dispatch_prompt.py#L16) — `run_handler_task`

## 106. matsuolab/BREMEN

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`e879275e5ac2`](https://github.com/matsuolab/BREMEN/tree/e879275e5ac2deece75876f5393b97fa8ab59669).

- [libs/misc/initial_configs/dynamics_model_config.py](https://github.com/matsuolab/BREMEN/blob/e879275e5ac2deece75876f5393b97fa8ab59669/libs/misc/initial_configs/dynamics_model_config.py#L9) — `get_activation`

## 107. Amirmohammadpiran/Connect4-AI

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`cbb5b1326811`](https://github.com/Amirmohammadpiran/Connect4-AI/tree/cbb5b1326811927a87a5a86d85b2a0d9d3365e56).

- [Graphical/graphical_alpha_beta_with_heuristic.py](https://github.com/Amirmohammadpiran/Connect4-AI/blob/cbb5b1326811927a87a5a86d85b2a0d9d3365e56/Graphical/graphical_alpha_beta_with_heuristic.py#L49) — `evaluate_slice`

## 108. MODFLOW-ORG/ModelingTools

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 2 files read at [`3b13500f62a3`](https://github.com/MODFLOW-ORG/ModelingTools/tree/3b13500f62a30b4d2d5ad4f84c44e02a0fa43942).

- [ModelArchiver/ArchiveSaveUnit.pas](https://github.com/MODFLOW-ORG/ModelingTools/blob/3b13500f62a30b4d2d5ad4f84c44e02a0fa43942/ModelArchiver/ArchiveSaveUnit.pas#L74) — `ArchiveNode`
- [EnhancedTemplateProcessor/ProcessTemplateUnit.pas](https://github.com/MODFLOW-ORG/ModelingTools/blob/3b13500f62a30b4d2d5ad4f84c44e02a0fa43942/EnhancedTemplateProcessor/ProcessTemplateUnit.pas#L83) — `ReadAndProcessTemplateLines`

## 109. BaDaaS/cryptography.academy

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Root inventory and selected paths. 1 file read at [`95dd08e28e38`](https://github.com/BaDaaS/cryptography.academy/tree/95dd08e28e384da15dd0a2ac695a8a05d91c9ed3).

- [README.md](https://github.com/BaDaaS/cryptography.academy/blob/95dd08e28e384da15dd0a2ac695a8a05d91c9ed3/README.md)

## 110. GrigoryEvko/crucible-notes

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 2 files read at [`618ac057085c`](https://github.com/GrigoryEvko/crucible-notes/tree/618ac057085c4c36618a75289d57ed0a0193b0b4).

- [decoded/sass-tools/sass_isa_parser.py](https://github.com/GrigoryEvko/crucible-notes/blob/618ac057085c4c36618a75289d57ed0a0193b0b4/decoded/sass-tools/sass_isa_parser.py#L132) — `_parse_bits_directive`
- [neuronx-runtime/wiki/theme/highlight.js](https://github.com/GrigoryEvko/crucible-notes/blob/618ac057085c4c36618a75289d57ed0a0193b0b4/neuronx-runtime/wiki/theme/highlight.js)

## 111. phire/simcopter_auto_decomp

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 1 file read at [`00bfa489c33c`](https://github.com/phire/simcopter_auto_decomp/tree/00bfa489c33cf283e88b7483edcd9f9eda804031).

- [sparkal/sound.cpp](https://github.com/phire/simcopter_auto_decomp/blob/00bfa489c33cf283e88b7483edcd9f9eda804031/sparkal/sound.cpp#L8) — `IDirectSound`

## 112. hacktoolspack/hack-tools

**Earlier listing.** Earlier additional-results group, which included code, documentation, package and game-code hits. The saved reply did not attach an individual hit to this row.

Recursive file inventory. 5 files read at [`f2f00f75c571`](https://github.com/hacktoolspack/hack-tools/tree/f2f00f75c5714295bd1157b8756f7bf2047bcc5d).

- [README.md](https://github.com/hacktoolspack/hack-tools/blob/f2f00f75c5714295bd1157b8756f7bf2047bcc5d/README.md)
- [AdobeMalwareClassifier.py](https://github.com/hacktoolspack/hack-tools/blob/f2f00f75c5714295bd1157b8756f7bf2047bcc5d/AdobeMalwareClassifier.py#L48) — `PEFile`
- [python-master/credit-card-numbers-generator.py](https://github.com/hacktoolspack/hack-tools/blob/f2f00f75c5714295bd1157b8756f7bf2047bcc5d/python-master/credit-card-numbers-generator.py#L50) — `completed_number`
- [aircrack-2.1/aireplay.c](https://github.com/hacktoolspack/hack-tools/blob/f2f00f75c5714295bd1157b8756f7bf2047bcc5d/aircrack-2.1/aireplay.c#L50) — `__packet`
- [BruteXSS/mechanize/_useragent.py](https://github.com/hacktoolspack/hack-tools/blob/f2f00f75c5714295bd1157b8756f7bf2047bcc5d/BruteXSS/mechanize/_useragent.py#L24) — `UserAgentBase`

## 113. openai/math

**Earlier listing.** Separate audit comparison recorded alongside the 112-repository list.

Root inventory and selected paths. 1 file read at [`4eaee8754825`](https://github.com/openai/math/tree/4eaee87548250b2682affda7d05d947c05554bae).

- [README.md](https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/README.md)

## 114. l3utterfly/llm-ltm

**Earlier listing.** Supplementary Layla mini-app dependency comparison.

Recursive file inventory. 3 files read at [`9a5c38202ced`](https://github.com/l3utterfly/llm-ltm/tree/9a5c38202ced851e732c1fadfe01a87ea4010b68).

- [README.md](https://github.com/l3utterfly/llm-ltm/blob/9a5c38202ced851e732c1fadfe01a87ea4010b68/README.md)
- [package.json](https://github.com/l3utterfly/llm-ltm/blob/9a5c38202ced851e732c1fadfe01a87ea4010b68/package.json)
- [src/libs/defensiveJsonParser.ts](https://github.com/l3utterfly/llm-ltm/blob/9a5c38202ced851e732c1fadfe01a87ea4010b68/src/libs/defensiveJsonParser.ts#L54) — `ParseOptions`

## 115. encryptogroup/ENCRYPTO_utils

**Earlier listing.** Supplementary dependency named by ABY’s submodule manifest.

Recursive file inventory. 1 file read at [`7b417c057849`](https://github.com/encryptogroup/ENCRYPTO_utils/tree/7b417c057849b2dd192a61042b4c4a5c193e0769).

- [README.md](https://github.com/encryptogroup/ENCRYPTO_utils/blob/7b417c057849b2dd192a61042b4c4a5c193e0769/README.md)

## 116. encryptogroup/OTExtension

**Earlier listing.** Supplementary dependency named by ABY’s submodule manifest.

Recursive file inventory. 1 file read at [`a9aa1ac94b7b`](https://github.com/encryptogroup/OTExtension/tree/a9aa1ac94b7b3f171424af26c211c13dd342f712).

- [README.md](https://github.com/encryptogroup/OTExtension/blob/a9aa1ac94b7b3f171424af26c211c13dd342f712/README.md)

