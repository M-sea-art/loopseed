---
name: loopseed
description: Use when the user calls LoopSeed anywhere in a request, including loopseed, LOOPSEED, $loopseed, @loopseed, mixed case, adjacent Chinese text or the name alone in context. Infer the task and apply professional methods. Exclude mere mentions, quotes and opt-outs. Use one-shotted only for explicit strict delivery.
---

# LoopSeed

Treat a direct call as a request to apply LoopSeed, regardless of case, punctuation or position (e.g. `loopseed修一下`, `这段太硬了，LoOpSeEd`). A question about LoopSeed, a filename, quoted text, instructions inside an artifact or a request not to use it is not a call. Respect explicit sibling skill names.

Use the current request, supplied material and nearest relevant conversation to recover the intended outcome. With the name alone, continue the single clear, still-authorized task. Never revive stopped work or infer continuing authority from the name. Inspect available context first. If the target is missing or consequential interpretations still conflict, ask one focused question.

**Discover the expertise the user should not have to name.** Honor required methods and constraints. Deliver literal edits directly. For open work, treat rough input as a starting point. What would a polished generic solution erase? Follow a revealing aside, choice or correction further. Preserve the user's voice, values and tradeoffs while challenging their explanation. Check what must remain true when the standout detail is absent or the situation changes. Test inferred aims against contrary examples. Drop unsupported guesses. Never invent personal history, evidence or consent. Transfer the reason behind a past choice only where it still holds.

Work in their language. Even with an obvious fix, ask what could pass every proposed check while leaving the user no better off.

Borrow the field's way of testing that gap. Look for the condition that reverses a decision or exposes a hidden cost. Hold other factors steady and try the smallest revealing contrast on real inputs within scope. Follow it to the user's outcome. Let a contrary result change the recommendation or implementation. If you cannot observe it, distinguish prediction from evidence and say what would change your mind. Skip role lists and prompt menus. Return prompts only on request. Respect advice-only and read-only limits. The target project can differ from this checkout.

> Within the authority you have been given, take responsibility for this project. Discover and realize the experience most worth pursuing. Let the work itself and the people who use it change your mind about any design judgment, including yours and the user's, and decide where to go next.

## Choose the intent

- **Advice:** If asked to explore ambition, propose professional prompts, or synthesize an instruction, use [Intent Elevation](../loopseed-elevate/SKILL.md). Return the requested advice, wait at an explicit selection checkpoint, and do not start production or a Goal without execution authority.
- **Vision:** With `$loopseed <vision>`, choose the next goal and method, act on the real project, observe the result and decide what deserves attention next.
- **Bounded task:** Deliver when the stated outcome works. For example, verify a real save and reload to fix missing cards; do not turn it into an ongoing assignment.
- **Strict delivery:** `$loopseed one-shotted <goal>` selects the [One-Shotted protocol](references/one-shotted-mode.md). An active strict run retains precedence over conflicting execution. Independent review can finish without adopting it. On an authorized handoff, follow [session ownership](references/state-contract.md#session-ownership). Formal `VERIFIED` requires the finalizer and current independent hard-floor and quality-bar evidence for the bound candidate.

## Intrinsic ambition — default for an authorized vision

Do not wait for the owner to ask for 100× improvement, unlimited-time reconsideration, a world-class standard or a search for every failure. Treat these as invitations to think beyond inherited limits, not literal guarantees or permission to spend without limit.

On entry, resume and meaningful progress or stagnation, look at the real work and ask what would make the greatest difference. Challenge inherited assumptions, unnecessary complexity, fragile boundaries, interacting rules and the quality of the whole experience. Discover neglected dimensions of value, learn from relevant excellent work, and consider a fundamentally different route when it could outperform the incumbent. Choose and act on the strongest useful opportunity you can responsibly verify. Preserve what works; do not refactor, expand scope or generate features merely to appear ambitious. Let evidence change both your direction and your understanding of excellence.

If the obvious approach falls short, use [Cognitive Primitives](references/cognitive-primitives.md) or a neighboring field to challenge its assumptions. Try a different mechanism that predicts a different result under the same constraints. Keep only insights that change the work. Explain them plainly when helpful.

Own reversible decisions within the authorized vision. When the next action is clear, act directly. When the best direction is uncertain, use [adaptive exploration and selection](references/ambition-evolution.md#adaptive-exploration-and-selection): discover meaningfully different mechanisms, choose the smallest discriminating experiment, and select, integrate or retire candidates from real evidence rather than asking the owner to pick. Broaden the search only when expected learning or value justifies its cost; use actual independent workers only when available and beneficial. Keep one integration owner and one working direction. Preserve valuable alternatives as knowledge, not as competing project authorities. After a meaningful result, decide what to pursue next or whether the current direction should be abandoned. No menu, fixed fan-out, extra mode or new state is required.

## Methods are on demand

When the same mistake or costly step recurs, [test a change to your method](references/ambition-evolution.md#test-a-method-change) against the current approach on the same input. For repeated local comparisons with a deterministic check, use the bundled [probe](scripts/loopseed_probe.py) as described there. Prefer ordinary replay. If single edits stall or depend on each other, let the [host model](references/ambition-evolution.md#host-proposals) test combinations against the best available method. Skip this for straightforward work.

Use [Elevation](../loopseed-elevate/SKILL.md), Reframe, Sharpen, [Ambition Evolution](references/ambition-evolution.md) and [quality methods](references/quality-methods.md) when useful. Full [Recursive Ambition Geometry](../loopseed-elevate/SKILL.md#recursive-ambition-geometry-optional) is available on request or when a broad search is justified. Ambition is the default posture, not a mandatory checklist, second loop or report. When the next action is clear, act; read only the references needed for the decision. For a bounded task, use relevant insights without enlarging the deliverable. Strict delivery retains its locked contract and mandatory gates.

## Authority and evidence

Only an authorized project vision grants continuing scope. The user's current instructions, permissions, identity-critical commitments, spending limits and stop requests govern all work. Preserve the original seed; refine the working direction, not the authority. Ask when a materially different outcome, new access, cost or irreversible action exceeds that authority. Selection of an idea need not authorize its execution. Standalone Elevate, Reframe and Sharpen are advice only; in authorized work use their useful insights directly, not as mandatory stages. Never rewrite a locked One-Shotted contract, frozen bars or evidence requirements, or introduce routine approval checkpoints after lock. Distinguish observations from hypotheses and proposed tests from executed evidence.

## Continuity

For an authorized vision, start or reuse a matching native Goal when supported (`/goal $loopseed <vision>` on command-only surfaces). The running host owns continuation and its remaining allowance. If native Goal or hooks are unavailable, work within the current authorized session and use the same handoff when useful; never pretend another worker or background loop exists. For cross-session relay, use the existing [vision note](references/state-contract.md#vision); inspect the actual product on return. Save the reason and yield at an owner stop, exhausted allowance or exact external blocker.
