# Changelog

## 0.12.2 — 2026-12-28

- Identify what could reverse a decision and build a check from the actual task. Revisit a prior method only where the same dependency still holds.
- Use the existing conversation or authorized vision note for a tested lesson and its limit. The vision reminder carries no note text. No new store, hook, gate or model training.

## 0.12.1 — 2026-12-28

- Apply a practitioner’s perspective to open questions, including advice. Trace what the person can know and do at the decision point. Test a premise shared by failed fixes. Inspired by [Lauren Tan’s PStack](ACKNOWLEDGEMENTS.md#pstack).
- Keep the existing vision loop, literal edits, human feedback and strict gates. No new mode, hook or state.

## 0.12.0 — 2026-12-27

- Make the name the method. Grow the seed: expand a plain sentence with expertise and ambition, then gather it into one direction. Run the loop: use the whole product, find the moment that matters most, make one change, compare it in use and decide what is next.
- Bring Recursive Ambition Geometry and the capability frontier into that first step. Their guidance is unchanged.
- Ask a real person to try the work early, and again after at most three rounds of experience changes. Their answer chooses the next round. Model scores and passing checks cannot stand in for it.
- Remove the method probe, host proposals and their replay tools. Their own comparisons showed [mixed results](https://github.com/M-sea-art/loopseed/blob/62c71fd/docs/reviews/method-replay.md) and [no measured gain in correctness](https://github.com/M-sea-art/loopseed/blob/62c71fd/docs/reviews/host-replay.md). The short written method for recurring mistakes stays. Existing `.loopseed/methods.json` files are no longer read and can be deleted.
- Strict delivery is unchanged. The effect of this version on real projects has not been measured yet.

## 0.11.1 — 2026-12-20

- Check where an apparently successful change could miss the intended outcome. Use a real contrast to challenge the proposed method, including on resume and in advice. Keep direct edits direct. [Paired observations and limits](docs/reviews/decision-contrast.md).

## 0.11.0 — 2026-12-19

- Let the active host propose and compose bounded configurations from measured contrasts. Keep ordinary replay by default. A verified prior can avoid model turns when it meets a declared target on fresh input. Reuse the existing store and preserve separate strict delivery checks.
- [Historical patch and regression comparisons](https://github.com/M-sea-art/loopseed/blob/62c71fd/docs/reviews/host-replay.md) report both wins and losses.

## 0.10.0 — 2026-12-19

- Add an optional standard-library [method probe](https://github.com/M-sea-art/loopseed/blob/62c71fd/skills/loopseed/scripts/loopseed_probe.py) with bounded evaluation, baseline retention, recombination and project-scoped recall. No new service or hook. [Ten-task comparison and limitations](https://github.com/M-sea-art/loopseed/blob/62c71fd/docs/reviews/method-replay.md).

- Adapt [Harness²](https://github.com/google-research/harness2) for recurring mistakes. Replay reversible method changes, check combined results and keep scoped lessons in existing notes. The prose workflow still works without the optional helper.

- Recognize direct natural-language LoopSeed calls. Select a professional method from the intended outcome and a discriminating observation, even for a short bounded request.
- Scope strict and legacy execution hooks to a matching session. Existing runs without an owner remain readable. For authorized strict handoffs see [resume-hooks](skills/loopseed/references/state-contract.md#session-ownership).
- Probe Windows Python candidates within a shared time budget. Keep the actual event for a single execution.
- Distinguish verified files, host discovery, activation and observed behavior in [installation checks](docs/reviews/natural-calls.md).

- Add Cognitive Evolution to the existing Cognitive Primitives method. Compare competing causes, combine complementary concepts, test the smallest useful distinction and check transfer before recommending a general rule.
- Bundle optional game polish examples for placement, impact timing and rewards. Add an installed-link check and publish the matched agent observations, including a case that still favored the baseline. Thanks to [Meta Alchemist](https://x.com/meta_alchemist/status/2132415643630579765) for the game development vocabulary guide.

- Make routine creative selection agent-owned inside an authorized vision: adapt between direct execution, concept discovery, genuinely different experiments and native parallel exploration according to uncertainty, value, risk and verification capacity.
- Connect Cognitive Primitives, Elevation, quality-diversity-inspired search, the existing Ratchet and evidence-backed reusable learning. Preserve a single integration owner, avoid routine selection menus and promote only integrated gains; no new engine, skill, state or dependency.
- Carry adaptive selection into vision resume context and test that strict ownership remains isolated. Document equal-budget behavior probes separately from deterministic compatibility; no measured creativity or AX gain is claimed.

- Add Cognitive Primitives inside the existing core and Elevate/Reframe skills: discover missing expert concepts, transfer methods across disciplines, synthesize ambitious testable directions, and feed observations back into the same vision loop. Bundle a bilingual starter catalog and worked examples; keep advice-only, bounded and strict authority intact. No new runtime, command, state format or dependency.

- Share exact-root, read-only project state selection between the existing relay CLI and native hooks; report invalid, expired and terminal state without authorizing execution. Reject linked state paths and preserve strict ownership.
- Harden setup against orphaned staging directories and linked/cache content; bundle the existing MIT notices with the skill copy, and verify them and portable status from an installed tree.

- Add a concise host-neutral AGENTS.md entry and explicit plain-language invocation; load only relevant methods and distinguish the target project from the source checkout.
- Add an optional offline project-local setup planner/applicator for the four sibling skills. Verify content, preserve unrelated skills, reject unmanaged/local changes, restore prior trees on ordinary apply failures, and report host discovery as unverified. No new execution engine, dependencies or automatic hook/Goal activation.
- Exercise setup and recovery boundaries in Linux and Windows CI; retain native plugin installation and the existing skill-only manual path.

- Make intrinsic ambition the default posture for authorized visions: proactively challenge limits, complexity, failure boundaries and quality judgments; improve agent experience by reducing recurring friction to verified progress. Keep specific methods on demand and bounded/advice/strict semantics unchanged.
- Carry the same posture through active vision SessionStart context without changing continuation, stop or budget ownership. Add hook regression coverage and an equal-budget cross-host AX behavior evaluation plan; no measured 100× gain is claimed.

- Add optional Ambition Evolution to the existing vision and Elevation skills: capability probes, inherited-constraint discovery, verification-paced expansion, disposable experiments and reusable failure knowledge.
- Keep experiment promotion distinct from discovery, respect existing authority and frozen strict acceptance, and revisit failed attempts only when conditions change and authorization still permits. No new skill, state format, runtime or mandatory metric.

- Refresh the bilingual product introduction and installation guidance; add an opt-in Codex repository marketplace and portable skill-only instructions.

- Add optional Recursive Ambition Geometry within Elevation: a quality-centered, project-specific expert exploration (full 10×10 on request), cross-perspective synthesis and evidence-triggered renewal of one working direction.
- Calibrate the agent's provisional understanding of excellence from real comparisons and criticism, without treating aspirations or self-assessment as evidence or changing locked acceptance.
- Distinguish quality dimensions from expert angles; synthesize ideas into coherent paths, cross-dimension relationships and integrated outcomes, reusing whole-product evidence rather than prescribing a geometric workflow.
- Reuse existing vision continuity, runtime and verification; no new command, scheduler, state format or dependency.

## 0.9.0

- Open the plugin or invoke `$loopseed <vision>` to pursue a project experience with agent-chosen goals and methods. A bounded task finishes when its requested outcome has been checked.
- Resume an authorized vision from `.loopseed.md` in a running Codex host. A new vision can name a finished One-Shotted run, while an active strict run retains precedence.
- Select `$loopseed one-shotted <goal>` for the existing independent hard-floor and quality-bar acceptance contract. Comparison and criticism techniques are also available on demand.
- Corrected the Windows hook commands for PowerShell and stopped verifier child processes when a command times out.

## 0.8.1

- Made game-quality criticism motion-aware: still-image superiority cannot prove animation, camera motion, battle readability, interaction, timing, feedback, or game-feel superiority when those surfaces materially depend on motion.
- Tightened the fresh Critic contract to prefer first-hand runtime observation: launch/play/operate/view the real candidate, capture critic-owned screenshots/clips/measurements, and disclose runtime-access limits instead of inheriting builder interpretation.
- Added Asset-in-Product discipline: generated or imported sprites, models, animations, materials, and effects may pass isolated sanity checks, but final product-quality PASS must come from the integrated scene when camera, scale, lighting, UI, animation, or runtime state materially affects the result.
- Added whole-product re-globalization after major Fan-out waves: integrate local winners, send one fresh critic across the complete product, find the single largest cross-surface inconsistency, and repair it before another major parallel wave.
- Added explicit Bar kinds: `Real Bar`, `Synthetic Bar`, and `Hybrid Bar`. When no meaningful real-world complement exists, the Lead may generate or construct an inspectable target and freeze it as a Synthetic Bar.
- Prevented Synthetic Bar goalpost drift: freeze before judging the corresponding candidate generation; rebind only under explicit product-authority change. A synthetic visual Bar cannot substitute for behavioral, interaction, or performance evidence.
- Updated the Seed Kernel instructions, Critic policy, plugin prompt, and Chinese production truth page without adding new schema, approval layers, or agent bureaucracy.
- Bumped One-Shotted runtime and plugin metadata to 0.8.1 and added regression coverage for the new kernel invariants.

## 0.8.0

- Restored Gauntlet as the non-overridable Seed Kernel: Goal → inspectable Bar → agent-owned decomposition → real output → fresh Critic → single biggest gap → bounded repair → ratchet.
- Split product-quality authority from runtime governance: **Gate is the floor; Bar is the ceiling.** Hard engineering/stage gates can no longer substitute for product-quality proof.
- Added first-class gate roles: `hard` and `bar`, plus CLI `add-gate --bar`.
- Made v0.8 `VERIFIED` require at least one required hard-floor gate and at least one required quality-bar gate, with all required gates backed by current bound evidence.
- Extended terminal reports with `hard_gates` and `quality_bar_gates` while preserving v0.7 receipt compatibility.
- Added status visibility for gate-role counts and current quality-bar state.
- Reframed creative dialogue as a material-ambiguity tool rather than the default center of the workflow; clear projects can go directly from Goal + Bar into production.
- Kept project context recovery, artifact/commit integrity, task ownership, no-idle scheduling, evidence ledgers, repair, and resume as the Runtime Shell supporting the kernel.
- Tightened Critic policy around real-output inspection, blind/equivalent comparison, one largest material gap, rollback of losing challengers, mirrored-order `INCONCLUSIVE`, and no silent bar softening.
- Preserved novelty protection: the Bar governs craft quality but cannot erase a load-bearing user concept merely to resemble the reference.
- Preserved bounded stop discipline: budget exhaustion, missing evidence, and no-progress are honest non-PASS outcomes; two materially similar no-progress rounds force root-cause replanning or structural reset.
- Updated the Chinese production usage guide and plugin metadata to v0.8.0.
- Added regression coverage proving that hard-floor PASS alone cannot finalize v0.8 and quality-bar PASS alone cannot finalize v0.8.

## 0.7.1

- Restored the C1.1 machine-evidence core without replacing v0.7 creative calibration or scheduling.
- Added real verifier command execution with preserved shell input, exit code, timeout, bounded output, Git HEAD, tracked/untracked candidate cleanliness, and artifact SHA-256 receipts.
- Added generation- and ledger-boundary-aware verification bindings so repaired candidates invalidate stale gate passes without timestamp races.
- Required human and visual PASS evidence to reference existing, hashed project artifacts.
- Required every `required:true` task to finish as `SUCCEEDED` and every optional task to receive an explicit terminal disposition before finalization.
- Added schema-backed, cross-ledger final-report validation with rollback on failed terminal writes.
- Added short transactional state locks and parallel verifier activity coordination so concurrent gate receipts merge without blocking task updates.
- Added ACTIVE v0.7 migration: legacy command claims become machine gates, pre-binding PASS references reset, cancelled legacy candidate arms can be marked optional, and locked creative briefs remain resumable.
- Classified terminal v0.7 receipts as legacy/unattested rather than silently re-signing them.
- Added deterministic attacks for false commands, timeouts, missing/drifting/symlinked artifacts, dirty or untracked candidate inputs, wrong HEAD, forged/orphaned evidence, unsettled tasks, concurrency, version downgrade, and terminal-report tampering.

## 0.7.0

- Added a dependency-free `task-graph.json` runtime for bounded One-Shotted Fan-out.
- Classified task relations as `HARD_DEPENDENCY`, `SOFT_ADVICE`, or `INDEPENDENT`.
- Added explicit `ALL_REQUIRED`, `FIRST_SUCCESS`, and `QUORUM` joins.
- Added safe runnable-batch scheduling with capacity and write-isolation checks.
- Added `NO_IDLE_WHILE_RUNNABLE`: a wait is rejected while safe work remains.
- Added task-level status, legal-wait recording, global BLOCKED protection, audit coverage, and regression tests.

## 0.3.0

- Added explicit `$loopseed one-shotted <goal>` autonomous completion mode.
- Defined One-Shotted as one human authorization rather than one model response.
- Added a dependency-free project-local control plane with goal, architecture, acceptance, expert, state, evidence, defect, and final-report contracts.
- Added the `BIND → PLAN → IMPLEMENT → VERIFY ↔ REPAIR → FINALIZE` state machine.
- Enforced independent gate verification: implementation owners cannot approve their own work.
- Made gate failure enter `REPAIR` and required verifier-authored evidence before PASS.
- Added fail-closed finalization, mandatory required gates, and P0/P1 defect blocking.
- Added two-round no-progress detection that forces root-cause replanning and a materially different route.
- Extended lifecycle hooks to resume One-Shotted state while preserving legacy `.loopseed.md` behavior.
- Added JSON schemas, reusable templates, CLI tests, hook compatibility tests, and CI validation.
- Added Chinese documentation.

## 0.2.0

- Reframed LoopSeed as a minimal natural-language activation protocol for plan-bound, exploration-driven Codex loops.
- Made single-thread execution the default and progressive escalation the efficiency rule.
- Added explicit Goal mode invocation guidance without pretending unavailable mechanisms are active.
- Added a mechanism ladder for subagents, worktrees, state relay, hooks, and scheduled recovery.
- Added a bounded `.loopseed.md` state contract with strict terminal-state semantics.
- Added optional trusted `SessionStart` and one-shot `Stop` hooks scoped to active LoopSeed state.
- Added standard-library tests and CI validation.
- Added Chinese documentation.

## 0.1.0

- Initial explicit goal-driven skill with exploration, delegation, verification, and progressive state.
