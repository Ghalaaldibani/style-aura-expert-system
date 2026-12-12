# Style Aura Expert System 👗🧠

A **rule-based expert system** in pure Python that identifies a user's fashion style from 10 multiple-choice questions. It uses a knowledge base of **25 prioritized IF-THEN rules**, a **forward-chaining** inference engine, **conflict resolution** and an **explanation facility** that shows exactly why it reached its answer.

Possible results: **Y2K · Old Money · Emo · Streetwear · Casual**

> This is the AI side of [Style Aura](https://github.com/Ghalaaldibani/style-aura), a digital closet app with a style quiz.

![Sample run with conflict resolution and explanation](docs/sample_run.png)

## How it works

| Component | What it does |
|---|---|
| **Knowledge base** | 25 IF-THEN rules (5 per style). Each rule has an ID, conditions, a conclusion and a priority: 2 for two-condition rules, 3 for the more specific three-condition rules. Every style has the same maximum score (11). |
| **Working memory** | Each answer becomes a fact (e.g. `color_dark`, `shoes_loafers`). |
| **Forward chaining** | Data-driven: each cycle scans all rules and fires every rule whose conditions are all known facts, adding its conclusion. Each rule fires once (refractoriness), and the engine stops when a cycle fires nothing new. |
| **Conflict resolution** | When rules for several styles fire: ① highest priority score → ② more fired rules → ③ stronger (more specific) rule → ④ rule order, and the user is told they are a mix. If no rule fires at all, **partial matching** picks the closest style. |
| **Explanation facility** | On request, prints every fired rule in IF/THEN form with the user's own answers, the score per style, how the conflict was resolved and the rules that support the final style. |
| **Interface** | Colored CLI with a progress bar, input validation (empty input, digits, symbols, multi-letter text and letters outside A–E are rejected and the question is asked again) and graceful handling of Ctrl+C and closed input. |

| Domain decision tree | System flowchart |
|---|---|
| ![Decision tree](docs/decision_tree.png) | ![Flowchart](docs/flowchart.png) |

## Test scenarios

```bash
python style_aura_expert_system.py test
```

| Scenario | Input | Fired rules | Result |
|---|---|---|---|
| 1. Clear single style | B × 10 | R5, R6, R7, R8, R23 (Old Money, score 11) | Old Money ✅ |
| 2. Mixed styles | B × 4, then A × 6 | Y2K: R3, R4 (5) vs. Old Money: R5, R23 (4) | Y2K ✅ (conflict resolved by priority score) |
| 3. Invalid input | Z, 7, empty, spaces, AB, ! before valid C answers | R9, R10, R11, R12, R24 | Emo ✅ (warns, re-asks, never crashes) |

**3 / 3 scenarios pass.**

## Run it
Python 3.8+ with no external libraries:

```bash
python style_aura_expert_system.py         # take the quiz
python style_aura_expert_system.py test    # run the 3 test scenarios
```

## Future work
A graphical interface, more styles, and certainty factors so results can show how strongly a user matches each style.
