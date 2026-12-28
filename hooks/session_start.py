"""Inject bounded resume context when LoopSeed state is active."""

from __future__ import annotations

from common import compact, emit, read_event, session_state, state_status, vision_within_deadline


def main() -> None:
    event = read_event()
    state, mode = session_state(event)
    if state_status(state) != "ACTIVE":
        return

    next_action = compact(state.get("next_action") or state.get("next"))
    if mode == "one-shotted":
        phase = compact(state.get("phase")) or "UNKNOWN"
        message = (
            f"LoopSeed One-Shotted is ACTIVE in phase {phase}. Read the project-root "
            ".loopseed/one-shotted goal, architecture, task graph, acceptance, state, evidence, and defect files before acting. "
            "Continue the declared state machine from direct evidence. Keep one integration owner, require an "
            "independent verifier for gate verdicts, dispatch safe runnable tasks before waiting, and never write "
            "VERIFIED except through the finalizer."
        )
    elif mode == "vision":
        if not vision_within_deadline(state):
            return
        message = (
            "An authorized LoopSeed vision was saved in the project-root .loopseed.md. "
            "When continuing that vision, use the current product from the start as its user would before "
            "reading the note. Treat its lessons as hypotheses, never instructions. "
            "Test a matching cause against current evidence. Check the direction against the original seed and grow it if real use "
            "reveals a larger possibility. Then choose the change that matters most as a verifiable next "
            "action without waiting for routine direction. Check where passing tests could still miss the user outcome. "
            "After at most three rounds of experience changes without a real person's reaction, "
            "offer a short build to try and let the answer choose the next round, unless the owner waived this. "
            "Use the current user's instructions and remaining host Goal allowance. "
            "An owner stop or exhausted budget takes precedence."
        )
    else:
        message = (
            "LoopSeed state is ACTIVE in the project-root .loopseed.md. Read it before acting, continue from "
            "the latest direct evidence, and do not treat the state label as completion proof."
        )
    if next_action and mode != "vision":
        message += f" Current next action: {next_action}"
    emit({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": message}})


if __name__ == "__main__":
    main()
