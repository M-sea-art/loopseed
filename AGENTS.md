# LoopSeed — agent entry

This is the shortest entry for an agent using or maintaining LoopSeed. Reading this file, cloning the repository or installing skills is not authority to start work on another project.

## Use LoopSeed

When the user calls LoopSeed anywhere in a request (case-insensitive, optional `$` or `@`, including adjacent Chinese text), read [the core skill](skills/loopseed/SKILL.md). A bare name can continue a clear authorized task. Infer the professional method from context and act within scope. Mentions, quoted examples and opt-outs do not activate it. The target project may differ from this checkout.

- Advice: return advice, not production.
- Bounded change: implement and verify the requested result, then stop.
- Authorized continuing vision: work from the real project and discover the next valuable, verifiable improvement without routine prompts.
- Strict delivery: read the [One-Shotted protocol](skills/loopseed/references/one-shotted-mode.md) and use its existing CLI and evidence contract.

Read specialist references only when they answer a real question. Do not preload the entire repository, generate a prompt menu, simulate experts or create another orchestration layer by default.

If continuing existing work, the optional read-only command below selects the exact project's state using the same rules as native hooks. From an installed skill, use its actual `scripts/loopseed_relay.py` path.

```sh
python skills/loopseed/scripts/loopseed_relay.py status --root "/path/to/project"
```

Its `resume_candidate` is not authorization or proof. Consult the [state contract](skills/loopseed/references/state-contract.md) for the applicable mode. Active strict state takes precedence; stopped, spent or invalid state is not authorization to restart. Inspect the actual project before acting. Use native Goal, subagents, browser, shell and hooks only when the host really exposes them. Without a persistent host, act in the available session and leave the existing compact handoff when appropriate. Without execution tools, provide advice and name the limitation; never fabricate a run.

## Install for the current project (only when authorized)

Prefer the host's supported native plugin installation. For a compatible project-local skill loader, the optional [setup tool](tools/loopseed_setup.py) copies and verifies the four complete sibling skill trees. It defaults to a read-only plan; add `--apply` only after checking the plan and confirming the requested destination. No network, hooks, Goal or product changes are performed by the tool.

```sh
python tools/loopseed_setup.py --project "/path/to/project" --skills-dir .agents/skills
python tools/loopseed_setup.py --project "/path/to/project" --skills-dir .agents/skills --apply
```

Use `.claude/skills` for the documented Claude Code skill-only layout, or the actual project-relative directory required by another compatible host. Do not guess a host's layout. A byte-verified copy does not prove host discovery; check discovery in the host itself. For an agent with no skill loader, use the core skill directly instead of claiming installation.

## Maintain this repository

Prefer a smaller, more legible core and evidence of real outcomes over more modes, files or ceremony. Preserve user authorization, one vision loop, the four sibling skills and strict acceptance semantics. Review changes in context. Run the repository's [tests](.github/workflows/test.yml), including:

```sh
python tools/verify_usage_guide_version.py
python -m compileall -q hooks skills/loopseed/scripts tests tools
python -m unittest discover -s tests -v
```

Distinguish deterministic checks from actual model behavior. Do not claim that a passed CI run proves 100× AX improvement.
