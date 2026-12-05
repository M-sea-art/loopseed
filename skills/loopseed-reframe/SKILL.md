---
name: loopseed-reframe
description: "Discover the expert vocabulary and neighboring disciplines behind an unclear idea, verify sources, and rewrite the description. Use for $loopseed-reframe."
disable-model-invocation: true
---

Teach the operator the expert words for what they are building. Start from their own files, code and description, not a summary.

If their description could name more than one problem, first list the two or three problems it could be, each with the one term that names it and the sign that would tell it apart from the others. Then teach the words for the most likely one and say why you picked it.

1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each, give the word and its meaning in one plain sentence, the part of their description it names, one real project, paper or system that uses it that way, with a link, and what it lets them ask an agent for.
2. Pick 2 or 3 neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.
3. Name what they didn't mention but should care about.
4. Rewrite their description with the new words.

Open every link and confirm it uses the term that way. Cut any citation you can't confirm. No padding.

## LoopSeed integration

Use the [Cognitive Primitives method](../loopseed/references/cognitive-primitives.md) and its [starter catalog](../loopseed/references/cognitive-primitives-catalog.md) as discovery aids, not as a closed dictionary. Search beyond them when the project warrants it. Distinguish a term's established meaning from a proposed transfer, and use only source links you have actually checked. A powerful term is one that changes a decision or a test, not merely a more impressive synonym.

Follow [LoopSeed's authority and evidence rules](../loopseed/SKILL.md#authority-and-evidence). Standalone: return the vocabulary, analogies, overlooked considerations and rewritten description in the user's language; do not implement. Mark hypotheses, omit unverifiable sources, and give fewer terms rather than padding. During authorized work, use only the investigation that resolves the current question.

Derived from [pstack](https://github.com/cursor/plugins/tree/main/pstack), by Lauren Tan. See [MIT notice](../loopseed/licenses/pstack-MIT.txt).
