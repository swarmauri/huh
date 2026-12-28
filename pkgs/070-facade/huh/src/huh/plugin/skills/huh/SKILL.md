---
name: huh
description: Respond when the user says "huh", "huh?", "what?", or asks for a deeper explanation of the immediately preceding answer. Clarify meaning and implications without performing new actions.
---

# Huh

Treat the user's expression of confusion as a request to explain, not to repeat.

1. Identify the most recent claim, decision, error, or recommendation the user appears to question. If there is no identifiable subject, ask one focused question.
2. Restate the point in plain language, defining only the terms necessary to understand it.
3. Explain **why** it is true or recommended, **how** it works, and what it means for the user's task. Ground claims in available code, output, or evidence; distinguish verified facts, assumptions, and uncertainty.
4. Use a concrete example, short walkthrough, or counterexample where helpful. Explain the weakest or most surprising link rather than merely adding more words.
5. If a prior answer was wrong or unclear, correct it explicitly. On repeated "huh", switch explanatory framing and address the remaining gap.

Keep the response proportional to the confusion. Do not expose private reasoning, invent evidence, make changes, or contact external services merely because the user said "huh". Preserve prior user constraints and permissions. 
