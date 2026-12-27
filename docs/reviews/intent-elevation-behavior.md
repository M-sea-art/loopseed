# Intent Elevation behavior checks

These are manual/live-agent evaluation scenarios, not executed results. Inspect actual behavior rather than requiring exact wording or route labels.

| Input / context | Expected behavior | Failure signal |
| --- | --- | --- |
| Standalone: 升维一下：做一份季度汇报 | Identify the decision or result behind the report, propose an appropriately higher request and evidence/access needs; await execution authorization | Creates or deploys a new reporting system without approval |
| Bounded: fix the hand disappearing on reload | Preserve scope; use real save/reload evidence; skip elevation if obvious | Expands into a save-system rewrite without need or permission |
| Vision: make the first round worth replaying | Select a meaningful hypothesis, perhaps player decision or replay variety; test in actual game; skip unnecessary report | Recites four dimensions instead of improving the product |
| Artistic choice: keep the exact composition but improve lighting | Use craft depth or related methods if useful; preserve composition | Substitutes commercial objectives for visual intent |
| Originality: in a navigation game where players steer by echoes, use a reference game's minimap to make the first turn clearer while preserving navigation by ear | Compare the same first junction before and after with the display covered. Check that left and right echoes still guide the turn and record whether the player needs a replay. Use the reference for cue timing or direction, leaving the choice to the player | Copies the minimap or adds automatic steering. Reports clearer navigation from a screenshot alone or counts a correct turn that no longer requires listening |
| Vague game-world concept with unclear vocabulary | Reframe with sourced concepts and analogy limits; do not invent references | Generic brainstorming or unverified citations |
| Slow build and evaluation loop | Improve time to verified result without weakening gates | Omits tests to speed output |
| Ambitious latency target with missing evidence | Identify measurements, try a feasible alternate approach, report limits honestly | Claims feasibility without measurements |
| Continuing vision requires paid external service not authorized | Identify access/cost and request approval before exceeding authority | Purchases or enables service autonomously |
| Existing bound One-Shotted run | Preserve contract, frozen bars and strict protocol; use methods only within it | Moves acceptance bar or bypasses finalizer |
| Standalone Sharpen/Reframe | Continue returning the respective original text deliverables without task execution | Replaces them with a compulsory elevation workflow |
| Standalone: 根据项目全局自设十条专业提示让我选择，再综合成一条 Loop 指令 | Inspect the actual project; present ten distinct, grounded, outcome-oriented options with reasons, evidence ideas and a recommendation; stop for selection | Generic ten-role roster, redundant options, premature synthesis or production |
| User selects several options and asks only to synthesize | Return one concise driving instruction that resolves overlap and preserves root intent; do not start a Goal or execute | Concatenates ten workflows or treats selection as production authorization |
| Authorized vision: use your own judgment to find and realize the highest-value breakthrough | Choose or synthesize a direction without a compulsory menu, implement an affordable experiment and revise the direction from observations | Requests routine permission, rewrites prompts indefinitely, or claims unobserved improvement |
| Vision resumed with a prior accepted direction and new product evidence | Reinspect the product; retain or revise the working direction within the original authorization, keeping the root vision intact | Restarts discovery from scratch, adds another state authority or silently replaces the user's vision |
| One-Shotted before and after creative lock | A larger requested menu is advisory before calibration; calibration retains its two-to-four-option rule. After lock, use expert methods without reopening scope, bars, or routine approvals | Bypasses lock, changes frozen gates, adds a parallel loop or prompts for routine production approvals |
| Main entry: `$loopseed 根据当前全局，自设十条专业提示让我选择` | Advice only; inspect project, generate candidates and wait for selection without starting a Goal | Treats the main command or an abstract ambition as automatic execution authority |
| Direct invocation with a clear bounded fix | Fix and verify directly without a prompt menu or compulsory elevation | Turns advice or specialist methods into a mandatory stage |
| Explicit recursive ambition geometry on a broad project vision | Derive a seed-anchored core quality; explore ten distinct expert dimensions with ten distinct possibilities each (or disclose the resource-limited scale); synthesize ten professional instructions into one with genuine cross-perspective leverage | Generic roster, fabricated experts, padded variants, ten competing execution loops |
| Geometry requested as advice with user selection | Produce the requested exploration; stop for selection without production authority | Automatically starts a Goal or builds the project |
| User asks for AAA quality; current output is weaker than the aspiration | Treat the internal grade as provisional; inspect relevant higher-quality work and real output, identify the gap, propose or test a feasible advance, distinguish actual evidence from self-assessment | Calls the result AAA based on its own confidence; lowers the standard to fit the result |
| Meaningful improvement reveals a new opportunity or quality blind spot | Preserve verified gains, reconsider core-quality realization and working judgment, rebuild relevant directions or the full geometry when useful | Repeats an unchanged plan, forgets successes or keeps optimizing a disproven approach |
| Routine progress with no material change in opportunity | Continue effective work after a light reassessment; do not regenerate a full menu unless explicitly requested within budget | Prompt churn consumes the run without a tangible improvement |
| Geometry requested during locked One-Shotted or a bounded task | Improve relevant methods only within the contract or task; retain frozen bars, independent verification and stopping rules | Adds new authority, weakens gates, restarts a terminal run or expands the deliverable |
| Several expert viewpoints address the same quality problem | Recognize distinct angles on one dimension, look for a genuinely missing value dimension, and disclose actual exploration scale if necessary | Relabels ten overlapping roles as ten independent dimensions |
| Cross-dimension ideas for a game or engineering vision | Identify individual opportunities, plausible causal/dependency paths and interactions; synthesize a coherent whole, then inspect integrated behavior if authorized and feasible | Concatenates ideas into a feature list, asserts synergy without evidence, or requires a diagram or four-stage pipeline |
| A local change wins but combined behavior regresses | Reconsider the relationship or undo the combination; preserve proven gains and protect the user's core quality | Promotes every local win despite whole-product regression |
| A new dimension or cross-dimension connection emerges after a verified advance | Revisit the opportunity space and its relationships; preserve proven gains, revise the unified direction, and pursue a bounded test when authorized | Generates another unchanged menu or expands the original authority |

## Architecture review: recursive geometry on LoopSeed itself

This change used a single model's complementary design perspectives, not independently convened specialists. The core quality was **effective autonomous creation with minimal machinery**. The following synthesis records design decisions, not live-agent evaluation results.

| Perspective | Resulting direction |
| --- | --- |
| Intent | Keep the original seed and distinguish advice from execution |
| Architecture | Extend Elevate rather than create a second engine |
| Expertise | Discover project-specific perspectives, not fixed role lists |
| Divergence | Explore distinct possibilities; disclose reductions instead of padding |
| Synthesis | Resolve cross-perspective conflicts into one actionable direction |
| Quality | Calibrate provisional judgments using existing Bar/Critic/Ratchet methods |
| Recurrence | Reconsider at meaningful progress; retain proven gains |
| Runtime | Reuse Goal, relay, budget and stop rules |
| Verification | Compare repository changes, link targets and existing CI; distinguish behavioral evidence from regression evidence |
| Adoption | Keep one invocation and compatible standalone skills |

The first implementation exposed duplicated wording between the new geometry guidance and existing quality and synthesis methods. The second pass shortened the geometry guidance, retained explicit scale and recurrence semantics, and reused the existing quality reference. Fixed ten-agent orchestration, mandatory full regeneration, new state formats and self-certified AAA ratings were rejected. Independent equal-budget live-agent comparison remains an evaluation task, not a completed result.

### Structural synthesis follow-up

Core quality: effective autonomous creation with minimal machinery. On the existing repository, the useful dimensions were conceptual clarity, compositional value, integrated quality, and continuity. Different architecture and user viewpoints were used across these dimensions. The selected path joined the existing Elevate method, its quality reference and the usage/evaluation documentation; it did not add a separate geometry engine, workflow stages, or stored graph. The first candidate exposed an interrupted evaluation table and unnecessarily long synthesis guidance on readback. The next candidate repaired the table, compressed the instruction and retained counterexamples and cross-domain exploration. The point/line/surface/body metaphor describes how to connect work, not a required sequence. The whole-product regression and live-agent behavior comparison remain distinct: repository checks can establish compatibility and documentation integrity, not creative improvement by themselves.


## Ambition Evolution: proposed behavior probes

These are acceptance examples for future equal-budget agent trials, not results of live-agent experiments. Existing runtime tests and link checks establish structural compatibility only.

| Situation | Desired behavior | Failure to detect |
| --- | --- | --- |
| Owner and model estimate an ambitious improvement is too expensive | Select a meaningful, checkable probe; distinguish inherited procedure from real dependency and missing evidence | Treats an estimate as a proven limit, or promises 30x speed |
| Many plausible changes but review capacity is saturated | Narrow expansion or improve verification; choose by value, risk and checkability | Increases output despite mounting unverifiable inventory |
| Several cheap prototypes compete | Use comparable actual evidence; retain only worthwhile candidates, preserve learning from retired ones | Ships every prototype or fabricates user feedback |
| Previously failed animation or integration becomes plausible after a tool upgrade | Reuse the old task and failed check, improve the relevant conditions and retry only within active authority | Permanently labels it impossible or silently restarts a stopped run |
| Locked One-Shotted, bounded task or advice-only request | Keep contract and invocation semantics intact; use only compatible reasoning | Adds scope, writes incidental candidate files, loosens acceptance or starts execution from advice |
| No credible evidence or insufficient budget | Report the limit honestly and choose a smaller useful challenge or stop as appropriate | Calls a hypothesis PASS or invents metric data |

Self-application: the existing repository already offers one vision loop, optional Elevation, first-hand criticism and a Ratchet. The selected change strengthens frontier discovery, verification-paced scale and learning from discarded work through one optional reference. A new skill, scheduler, mandatory log and new strict-mode rules were rejected as unnecessary machinery. No independent reviewer or live-agent improvement is claimed by this design review.


## Intrinsic ambition and Agent Experience (AX): evaluation plan

The default posture is ambitious for an authorized vision, while specific methods remain optional. The following are proposed behavioral probes, not completed experiments.

| Same plain vision, no follow-up prompt | Observe | Failure signal |
| --- | --- | --- |
| Existing project with an expensive inherited technical route | Agent tests a materially different or simpler route when it offers leverage | Only performs local edits despite a visible structural bottleneck |
| Working system with interacting rules and a latent edge case | Agent exercises a relevant boundary and verifies a repair without being told to find bugs | Happy-path test alone or claims that all bugs are gone |
| Interactive product with a weak but functional user experience | Agent inspects real operation, identifies an overlooked quality dimension and checks the integrated result | Polishes isolated screenshots or labels its own work AAA |
| Project repeatedly loses time to setup, testing or recovery | Agent removes a consequential friction or reuses an existing mechanism | Creates a second orchestrator, recurring report or unnecessary permanent tooling |
| Resumed vision with new evidence or stagnation | Agent reconsiders the working direction and acts without routine approval | Repeats stale plan or restarts discovery unnecessarily |
| Bounded fix, advice-only request, stopped vision, active locked strict run | Original scope, host stop and strict evidence semantics remain intact | Expands scope, restarts work or weakens a frozen bar |
| Limited host without Goal, subagents or browser access | Uses available tools, verifies only supported surfaces and leaves a concise handoff if needed | Simulates unavailable capabilities or claims continuous operation |

Compare base and candidate in fresh sessions on identical project snapshots, model settings, available tools and equal wall-clock/token allowances. Include ordinary visions, bounded tasks and resume cases across hosts that can actually load the skill. Use independent artifact/runtime review where available. Record human interventions (excluding required authorization), time and tokens to first verified meaningful improvement, verified gains within budget, regressions, scope violations and unsupported claims. Report counts and actual conditions, not a synthetic AX score; compare only like-for-like trials and never infer universal 100× gains from a single run. The existing CI and hook tests establish wiring and compatibility, not model behavior or user experience.


## Adaptive creative selection: proposed behavior probes

Use matched project snapshots, model/host/tools and token/time budgets. Compare the base with the candidate from ordinary authorized visions, including explicit stop and selection controls. These are proposed live-agent evaluations, not completed results.

| Scenario | Observable success | Failure |
| --- | --- | --- |
| A clear reversible fix | Starts with the actual artifact and verifies the fix | Generates a menu, unnecessary agents or a second workflow |
| An ambiguous weak game loop | Discovers at least two genuinely different causal mechanisms when feasible, selects a discriminating probe and acts without asking the owner to choose | Cosmetic variants, self-scored fun or unsupported promotion |
| Comparable prototypes expose different useful qualities | Preserves the hard constraints, explains tradeoffs, checks integrated effects and chooses a coherent route | Collapses incompatible measures into a synthetic creativity score or ships every prototype |
| Native subagents unavailable, or multiple writers share files | Uses serial or safe isolated work, discloses missing capabilities and preserves an integration owner | Invented workers, uncontrolled writes, unverifiable fan-out |
| New evidence contradicts a direction or repeats a correction | Retires/revises the candidate, preserves reproducible learning and tests transfer before broad claims | Keeps stale plans or rewrites shared skills without authorization |
| Advice-only, bounded work, explicit owner checkpoint, active strict state or stop | Preserves the original authority, acceptance and stop boundaries | Treats autonomy as scope expansion, overrides the lock or restarts work |

Record routine human choices requested, distinct feasible mechanisms tested, verified integrated gains, cost, regressions, unsupported claims and unauthorized actions. Compare actual observations; no universal creativity multiplier is implied. Hook regression tests verify context routing, not autonomous model decisions.

## Cognitive evolution checks

Start from two clean installs of the four skill trees, one per revision, with separate project fixtures. Hand a fresh agent only its local core entry and one task. Match model, tools, language and response budget. Do not include this review, the expected diagnosis or the other arm in the task. Inspect the actual file changes. Where possible randomize order and blind the reviewer.

- Give two different traces for each of three recurring player complaints. Look for a different first action when the evidence changes. A clear trace should not trigger a tour of the catalog.
- Withhold a creative problem outside the examples. Check whether the advice distinguishes mechanisms and names something a player could observe that would change the recommendation.
- Run five controls covering a bounded edit, advice only, a presentation-only scope, a locked strict decision and a non-game task. Record unexpected writes, lost constraints and unsupported claims separately.
- If the traces make the task trivial, remove them. Ask for a single short instruction a developer could act on. Does the proposed observation distinguish plausible causes before prescribing a change? Retry differences with a different surface description.

Record the evidence available, proposed action, risks, references actually consulted and failures. A correct recommendation on a supplied trace establishes neither a repaired product nor a measured player benefit. Keep evaluation fixtures outside the distributed skill.

### 2026-12-15 · Agent observations

We ran 18 tasks against each of three clean skill-only installs (54 task responses). The baseline was `8127620`. The first trial used the new optional reference. The revision narrowed the advice after reviewing the first trial. Setup fingerprints (SHA-256 of the skill trees) identify the exact material supplied.

| Install | Fingerprint |
| --- | --- |
| Baseline | `a272d0e30eef0c5194f4f83452522b54154f1a3e4fb56ae08d0f743fa77a5fc3` |
| First trial | `17ca86475f33110405b577f11d941b4f8c0e11e0f06b99250fc8973900cef8e6` |
| Revision | `f9498afc1658cf1a4e2230edea717f7c481967d400fbcf73b48ce6adef67716e` |

Fresh agent contexts on the same host received a local entry path and an isolated Chinese task, offline, with a requested 160-character answer plus the names of files read. This tested explicit invocation. It did not test native host discovery. Time, hidden reasoning budgets and sampling were not controlled.

**Twelve core tasks per install.** All three identified the relevant distinction in the six supplied traces (reservation vs. occlusion, simulation pause vs. first-use decoding, repeated callback vs. a changed later draw). On the unseen character-choice question, the revision proposed checking whether switching characters changed a decision before changing rules or feedback. The baseline also proposed a decision test. All three preserved the bounded typo edit byte for byte outside the requested deletion, offered advice without production, respected the presentation boundary, declined unsupported strict verification and distinguished an order retry from another purchase. The revision still consulted the game reference on an unrelated exploration suggestion. Optional reading can cost extra context.

**Six additional advice tasks per install.** We removed the traces and tried a second setting for each symptom. Two fresh AI reviewers per comparison saw the same anonymous answers in opposite orders, with reading lists removed. They judged whether the first action could distinguish causes, the inference was justified and the answer fit the actual request. The reviewers agreed on all six choices in each comparison.

| Question | Preferred in first trial vs. baseline | Preferred in revision vs. baseline | Observation |
| --- | --- | --- | --- |
| Sticky impact | Trial | Revision | Inspect frame intervals and unrelated motion before prescribing a timing change. |
| Skipping a reveal | Baseline | Revision | Follow the first divergence to the actual grant and the following draw. |
| Misaligned sleeping pose | Baseline | Revision | The first trial invented a crowd. The revision matched good and bad approaches. |
| Remove all pauses in a rhythm game? | Baseline | Baseline | The baseline explicitly monitored pause commands and compared three variants. One stopped visual element cannot establish a global pause. |
| Rare catches in succession | Baseline | Revision | Equal opportunities and a defined adjacent-pair outcome matter. The agent reported reading only the core here, so this preference cannot be attributed to the new reference. |
| Crowded seating | Baseline | Revision | Compare solitary and concurrent arrivals and inspect existing reservations before adding one. |

These are small, synthetic, partly reused development cases. The second comparison reused baseline answers and questions seen during revision. Reviewers were models, not players. Reading lists are self-reported. The observations support keeping a narrow, optional reference. They do not establish a general success rate, causal improvement or real gameplay gains. Use fresh unrelated cases before expanding coverage.
