"""Style Aura: a rule-based expert system that identifies a fashion style.

Run the quiz:   python style_aura_expert_system.py
Run the tests:  python style_aura_expert_system.py test
"""
import builtins
import os
import sys
from typing import Dict, List, Set

# ===============================
# Knowledge Base
# ===============================
class Rule:
    """Represents an IF-THEN rule."""

    def __init__(self, rule_id, conditions, conclusion,
                 description, priority):
        self.rule_id = rule_id
        self.conditions = set(conditions)
        self.conclusion = conclusion
        self.description = description
        self.priority = priority

class InteractiveExpertSystem:

    def __init__(self):
        # ------------------------
        # Rule base (25 IF-THEN rules)
        # ------------------------
        self.rules: List[Rule] = [

            # Y2K
            Rule("R1", ["color_bright", "top_baby_tee"],
                 "style_y2k", "Bright colors and baby tees.", 2),

            Rule("R2", ["pants_low_rise", "accessory_colorful"],
                 "style_y2k", "Low-rise jeans and colorful accessories.", 2),

            Rule("R3", ["outer_cropped", "bag_mini"],
                 "style_y2k", "Cropped jackets and mini bags.", 2),

            Rule("R4", ["look_y2k", "music_pop", "outfit_trendy"],
                 "style_y2k", "Y2K look, pop music and trendy outfits.", 3),

            # Old Money
            Rule("R5", ["color_classic", "pants_tailored"],
                 "style_old_money", "Classic colors and tailored trousers.", 2),

            Rule("R6", ["shoes_loafers", "accessory_classic"],
                 "style_old_money", "Loafers and classic accessories.", 2),

            Rule("R7", ["outer_blazer", "bag_classic"],
                 "style_old_money", "Blazers and classic bags.", 2),

            Rule("R8", ["look_old_money", "music_jazz", "outfit_elegant"],
                 "style_old_money", "Classic look, jazz and elegance.", 3),

            # Emo
            Rule("R9", ["color_dark", "top_band"],
                 "style_emo", "Dark colors and band T-shirts.", 2),

            Rule("R10", ["shoes_boots", "accessory_chains"],
                 "style_emo", "Combat boots and chains.", 2),

            Rule("R11", ["outer_leather", "bag_chains"],
                 "style_emo", "Leather jackets and bags with chains.", 2),

            Rule("R12", ["look_emo", "music_rock", "outfit_alternative"],
                 "style_emo", "Alternative look and rock music.", 3),

            # Streetwear
            Rule("R13", ["top_oversized", "pants_baggy"],
                 "style_streetwear", "Oversized tops and baggy jeans.", 2),

            Rule("R14", ["shoes_chunky", "music_hiphop"],
                 "style_streetwear", "Chunky sneakers and hip-hop.", 2),

            Rule("R15", ["outer_oversized", "bag_crossbody"],
                 "style_streetwear", "Oversized jackets and crossbody bags.", 2),

            Rule("R16", ["look_streetwear", "outfit_urban", "accessory_caps"],
                 "style_streetwear", "Urban look and caps.", 3),

            # Casual
            Rule("R17", ["top_plain", "pants_regular"],
                 "style_casual", "Plain T-shirts and regular jeans.", 2),

            Rule("R18", ["shoes_simple", "outfit_comfort"],
                 "style_casual", "Simple sneakers and comfort.", 2),

            Rule("R19", ["outer_simple", "bag_simple"],
                 "style_casual", "Simple jackets and everyday bags.", 2),

            Rule("R20", ["look_casual", "music_mixed", "accessory_minimal"],
                 "style_casual", "Casual look and minimal accessories.", 3),

            # Additional Rules
            Rule("R21", ["color_bold", "top_oversized"],
                 "style_streetwear", "Bold colors and oversized tops.", 2),

            Rule("R22", ["color_neutral", "outfit_comfort"],
                 "style_casual", "Neutral colors and comfortable outfits.", 2),

            Rule("R23", ["top_polo", "pants_tailored"],
                 "style_old_money", "Polo shirts and tailored trousers.", 2),

            Rule("R24", ["pants_ripped", "top_band"],
                 "style_emo", "Ripped jeans and band T-shirts.", 2),

            Rule("R25", ["shoes_platform", "bag_mini"],
                 "style_y2k", "Platform shoes and mini bags.", 2),
        ]
        # ------------------------------
        # Questions and options (facts)
        # ------------------------------
        self.questions = [

            {
                "question": "What colors do you prefer?",
                "options": {
                    "A": ("Bright or pastel", "color_bright"),
                    "B": ("Beige, cream or navy", "color_classic"),
                    "C": ("Black or dark", "color_dark"),
                    "D": ("Bold colors", "color_bold"),
                    "E": ("Simple neutrals", "color_neutral")
                }
            },

            {
                "question": "What tops do you prefer?",
                "options": {
                    "A": ("Baby tees", "top_baby_tee"),
                    "B": ("Polo shirts", "top_polo"),
                    "C": ("Band T-shirts", "top_band"),
                    "D": ("Oversized tops", "top_oversized"),
                    "E": ("Plain T-shirts", "top_plain")
                }
            },

            {
                "question": "What pants do you prefer?",
                "options": {
                    "A": ("Low-rise jeans", "pants_low_rise"),
                    "B": ("Tailored trousers", "pants_tailored"),
                    "C": ("Black ripped jeans", "pants_ripped"),
                    "D": ("Baggy jeans", "pants_baggy"),
                    "E": ("Regular jeans", "pants_regular")
                }
            },

            {
                "question": "What shoes do you prefer?",
                "options": {
                    "A": ("Platform shoes", "shoes_platform"),
                    "B": ("Loafers", "shoes_loafers"),
                    "C": ("Combat boots", "shoes_boots"),
                    "D": ("Chunky sneakers", "shoes_chunky"),
                    "E": ("Simple sneakers", "shoes_simple")
                }
            },

            {
                "question": "What accessories do you like?",
                "options": {
                    "A": ("Colorful jewelry", "accessory_colorful"),
                    "B": ("Classic watches", "accessory_classic"),
                    "C": ("Chains", "accessory_chains"),
                    "D": ("Caps", "accessory_caps"),
                    "E": ("Minimal accessories", "accessory_minimal")
                }
            },

            {
                "question": "What matters most in your outfit?",
                "options": {
                    "A": ("Trendy look", "outfit_trendy"),
                    "B": ("Elegance", "outfit_elegant"),
                    "C": ("Alternative look", "outfit_alternative"),
                    "D": ("Urban look", "outfit_urban"),
                    "E": ("Comfort", "outfit_comfort")
                }
            },

            {
                "question": "What music do you prefer?",
                "options": {
                    "A": ("Pop", "music_pop"),
                    "B": ("Jazz", "music_jazz"),
                    "C": ("Rock", "music_rock"),
                    "D": ("Hip-hop", "music_hiphop"),
                    "E": ("Mixed genres", "music_mixed")
                }
            },

            {
                "question": "What outerwear do you prefer?",
                "options": {
                    "A": ("Cropped jackets", "outer_cropped"),
                    "B": ("Blazers", "outer_blazer"),
                    "C": ("Leather jackets", "outer_leather"),
                    "D": ("Oversized jackets", "outer_oversized"),
                    "E": ("Simple jackets", "outer_simple")
                }
            },

            {
                "question": "What bags do you prefer?",
                "options": {
                    "A": ("Mini bags", "bag_mini"),
                    "B": ("Classic bags", "bag_classic"),
                    "C": ("Black bags with chains", "bag_chains"),
                    "D": ("Crossbody bags", "bag_crossbody"),
                    "E": ("Everyday bags", "bag_simple")
                }
            },

            {
                "question": "What is your ideal outfit?",
                "options": {
                    "A": ("Colorful 2000s look", "look_y2k"),
                    "B": ("Classic elegant look", "look_old_money"),
                    "C": ("Dark alternative look", "look_emo"),
                    "D": ("Oversized urban look", "look_streetwear"),
                    "E": ("Simple comfortable look", "look_casual")
                }
            }
        ]
        # --------------------------
        # Working memory
        # --------------------------
        self.facts: Set[str] = set()
        self.asked_questions: Set[str] = set()

        # ------------------------------------------------
        # Inference results (filled by the inference engine)
        # ------------------------------------------------
        self.fired_rules: List[Dict] = []     # every rule that fired + why
        self.style_scores: Dict[str, int] = {}
        self.final_style: str = ""
        self.resolution_note: str = ""

    # ==========================================================
    # Inference Engine & Explanation Facility
    # ==========================================================

    # Readable names for the final conclusions
    STYLE_NAMES = {
        "style_y2k": "Y2K",
        "style_old_money": "Old Money",
        "style_emo": "Emo",
        "style_streetwear": "Streetwear",
        "style_casual": "Casual",
    }

    def fact_to_text(self, fact: str) -> str:
        """Turns a fact code (e.g. 'color_dark') into the answer text
        the user chose (e.g. 'Black or dark')."""
        for q in self.questions:
            for text, code in q["options"].values():
                if code == fact:
                    return text
        return self.STYLE_NAMES.get(fact, fact)

    # ------------------------------------------------------------------
    # 1) Forward Chaining
    # ------------------------------------------------------------------
    def forward_chaining(self) -> None:
        """Data-driven inference: start from the user's facts and keep
        firing every rule whose conditions are all in working memory,
        adding its conclusion, until a full pass fires nothing new."""
        self.fired_rules = []
        fired_ids: Set[str] = set()
        cycle = 0

        while True:
            cycle += 1
            new_rule_fired = False

            for rule in self.rules:
                if rule.rule_id in fired_ids:
                    continue    # each rule fires only once (refractoriness)

                # IF part: every condition must already be a known fact
                if rule.conditions.issubset(self.facts):
                    fired_ids.add(rule.rule_id)
                    new_rule_fired = True

                    # THEN part: add the conclusion to working memory
                    self.facts.add(rule.conclusion)

                    # Keep a record for the explanation facility
                    self.fired_rules.append({
                        "cycle": cycle,
                        "rule": rule,
                        "matched": sorted(rule.conditions),
                    })

            if not new_rule_fired:
                break       # no new rule can fire -> stop

    # ------------------------------------------------------------------
    # 2) Conflict Resolution
    # ------------------------------------------------------------------
    def resolve_conflict(self) -> str:
        """Chooses ONE final style when rules for several styles fired.

        Strategy (applied in order):
          a) Priority-weighted score: each fired rule adds its priority
             to its style. A style backed by more rules, or by stronger
             (3-condition) rules, scores higher.
          b) Tie -> the style with more fired rules wins.
          c) Still tied -> the style whose strongest fired rule has the
             higher priority (specificity).
          d) Still tied -> the style that appears first in the rule
             base (rule order), and the tie is reported to the user.
          e) No rule fired at all -> fallback: partial matching, the
             style whose rule conditions share most of the user's facts.
        """
        self.style_scores = {}
        rule_count: Dict[str, int] = {}
        best_priority: Dict[str, int] = {}

        for record in self.fired_rules:
            rule = record["rule"]
            style = rule.conclusion
            self.style_scores[style] = self.style_scores.get(style, 0) + rule.priority
            rule_count[style] = rule_count.get(style, 0) + 1
            best_priority[style] = max(best_priority.get(style, 0), rule.priority)

        # e) Fallback when no rule fired
        if not self.style_scores:
            return self._partial_match_fallback()

        # Order of first appearance in the rule base (used for step d)
        rule_order = []
        for rule in self.rules:
            if rule.conclusion not in rule_order:
                rule_order.append(rule.conclusion)

        ranking = sorted(
            self.style_scores,
            key=lambda s: (-self.style_scores[s],      # a) higher score
                           -rule_count[s],             # b) more rules
                           -best_priority[s],          # c) stronger rule
                           rule_order.index(s)))       # d) rule order

        winner = ranking[0]

        if len(ranking) == 1:
            self.resolution_note = "Only one style had rules fire, so no conflict."
        else:
            runner_up = ranking[1]
            w, r = self.STYLE_NAMES[winner], self.STYLE_NAMES[runner_up]
            if self.style_scores[winner] > self.style_scores[runner_up]:
                self.resolution_note = (f"Conflict between {len(ranking)} styles: "
                                        f"{w} won with the highest priority score.")
            elif rule_count[winner] > rule_count[runner_up]:
                self.resolution_note = (f"{w} and {r} tied on score; "
                                        f"{w} won because more of its rules fired.")
            elif best_priority[winner] > best_priority[runner_up]:
                self.resolution_note = (f"{w} and {r} tied on score and rule count; "
                                        f"{w} won because it had a stronger rule.")
            else:
                self.resolution_note = (f"{w} and {r} are fully tied - you are a mix "
                                        f"of both. {w} was chosen by rule order.")

        self.final_style = winner
        self.facts.add("final_" + winner)
        return winner

    def _partial_match_fallback(self) -> str:
        """Used only when no rule fired: for each style, count how many of
        the user's facts appear in the conditions of that style's rules."""
        user_facts = {f for f in self.facts if not f.startswith("style_")}
        matches: Dict[str, int] = {}
        for rule in self.rules:
            matches.setdefault(rule.conclusion, 0)
        for style in matches:
            style_conditions: Set[str] = set()
            for rule in self.rules:
                if rule.conclusion == style:
                    style_conditions |= rule.conditions
            matches[style] = len(user_facts & style_conditions)

        # max() keeps the first style in rule order when there is a tie
        winner = max(matches, key=lambda s: matches[s])
        self.style_scores = matches
        self.resolution_note = ("No rule fired completely (answers were very mixed), "
                                "so the closest style by partial matching was chosen.")
        tied = [s for s in matches if matches[s] == matches[winner]]
        if len(tied) > 1:
            names = ", ".join(self.STYLE_NAMES[s] for s in tied)
            self.resolution_note += (f" Tie between {names}; "
                                     f"{self.STYLE_NAMES[winner]} was chosen by rule order.")
        self.final_style = winner
        self.facts.add("final_" + winner)
        return winner

    # ------------------------------------------------------------------
    # 3) Explanation Facility
    # ------------------------------------------------------------------
    def explain(self) -> None:
        """Explains WHY the final style was reached: which rules fired,
        which of the user's answers matched each rule, and how the
        conflict was resolved."""
        print("\n==================================================")
        print("         EXPLANATION - Why this style?")
        print("==================================================")

        if self.fired_rules:
            print("\nRules that fired (Forward Chaining trace):")
            for record in self.fired_rules:
                rule = record["rule"]
                answers = " + ".join(self.fact_to_text(c) for c in record["matched"])
                print(f"  [{rule.rule_id}] cycle {record['cycle']} | priority {rule.priority}")
                print(f"     IF   {answers}")
                print(f"     THEN {self.STYLE_NAMES[rule.conclusion]}  ({rule.description})")
        else:
            print("\nNo rule had all of its conditions met.")

        label = "Priority score" if self.fired_rules else "Matching answers"
        print(f"\n{label} per style:")
        for style, score in sorted(self.style_scores.items(), key=lambda x: -x[1]):
            print(f"  - {self.STYLE_NAMES[style]:<11}: {score}")

        print("\nConflict resolution:")
        print("  " + self.resolution_note)

        # Trace back: the rules that support the final conclusion
        support = [r["rule"].rule_id for r in self.fired_rules
                   if r["rule"].conclusion == self.final_style]
        print(f"\nFinal style: {self.STYLE_NAMES[self.final_style]}")
        if support:
            print("Supported by rules: " + ", ".join(support))
        print("==================================================\n")

    def infer(self) -> str:
        """Runs the full inference pipeline on the facts in working memory."""
        self.forward_chaining()
        return self.resolve_conflict()


# ----------------------------------------------------------------------
# Interactive Interface, Input Validation, Error Handling & Tests
# ----------------------------------------------------------------------

WIDTH = 60  # width of the boxes / lines in the terminal

# Enable ANSI colors (also works on Windows 10+ terminals)
os.system("")
USE_COLOR = sys.stdout.isatty()


def color(text: str, code: str) -> str:
    """Wraps text in an ANSI color code (only if the terminal supports it)."""
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


def bold(t): return color(t, "1")
def cyan(t): return color(t, "96")
def green(t): return color(t, "92")
def yellow(t): return color(t, "93")
def red(t): return color(t, "91")
def magenta(t): return color(t, "95")


# Name + description shown on the final result screen
STYLE_INFO = {
    "style_y2k": ("Y2K",
                  "Colorful, playful and nostalgic - baby tees, low-rise "
                  "jeans and mini bags straight from the 2000s."),
    "style_old_money": ("Old Money",
                        "Quiet luxury - classic colors, tailored pieces, "
                        "loafers and timeless elegance."),
    "style_emo": ("Emo",
                  "Dark and expressive - band tees, boots, chains "
                  "and leather with an alternative attitude."),
    "style_streetwear": ("Streetwear",
                         "Urban and bold - oversized fits, baggy jeans, "
                         "chunky sneakers and hip-hop energy."),
    "style_casual": ("Casual",
                     "Easygoing and comfortable - plain tees, regular "
                     "jeans and simple everyday pieces."),
}


# ----------------------------------------------------------------------
# 1) Display helpers
# ----------------------------------------------------------------------
def print_line(char: str = "=") -> None:
    print(cyan(char * WIDTH))


def print_banner() -> None:
    """Welcome screen."""
    print()
    print_line("=")
    print(bold(cyan("STYLE AURA".center(WIDTH))))
    print(cyan("Fashion Style Expert System".center(WIDTH)))
    print_line("=")
    print("Answer 10 short questions and we will find your style.")
    print("Type the LETTER of your answer (A-E) and press Enter.")
    print("Press Ctrl+C at any time to exit.\n")


def progress_bar(current: int, total: int) -> str:
    """Example: [######----] 6/10"""
    filled = int(10 * current / total)
    return f"[{'#' * filled}{'-' * (10 - filled)}] {current}/{total}"


def print_question(q: dict, number: int, total: int) -> None:
    """Prints one question with its options in an organized layout."""
    print()
    print_line("-")
    print(bold(f"Question {number} of {total}") + "   " + progress_bar(number, total))
    print_line("-")
    print(bold(q["question"]) + "\n")
    for letter, (text, _code) in q["options"].items():
        print(f"   {yellow(letter)})  {text}")
    print()


# ----------------------------------------------------------------------
# 2) Input validation (sanitization + re-prompting)
# ----------------------------------------------------------------------
def ask_question(q: dict, number: int, total: int) -> str:
    """Shows a question and keeps asking until the user enters a valid
    letter. Never crashes on bad input: empty input, digits, symbols,
    letters outside the options and multi-character text are all
    rejected with a clear warning and the question is asked again.
    Returns the chosen fact code (e.g. 'color_dark')."""
    valid_letters = list(q["options"].keys())          # ['A','B','C','D','E']
    allowed = ", ".join(valid_letters)

    print_question(q, number, total)

    while True:
        raw = input(f"Your answer ({allowed}): ")
        answer = raw.strip().upper()                   # sanitize

        if answer == "":
            print(red("  [!] You pressed Enter without typing anything."))
        elif answer.isdigit():
            print(red(f"  [!] '{answer}' is a number. Please use a letter, not a digit."))
        elif len(answer) != 1:
            print(red(f"  [!] '{raw.strip()}' is too long. Enter ONE letter only."))
        elif answer not in valid_letters:
            print(red(f"  [!] '{answer}' is not a valid option."))
        else:
            text, fact = q["options"][answer]
            print(green(f"  [OK] You chose {answer}) {text}"))
            return fact

        print(yellow(f"      Please enter one of: {allowed}"))


def ask_yes_no(prompt: str) -> bool:
    """Yes/No question with the same validation + re-prompting."""
    while True:
        answer = input(prompt + " (Y/N): ").strip().upper()
        if answer in ("Y", "YES"):
            return True
        if answer in ("N", "NO"):
            return False
        print(red("  [!] Please type Y or N."))


# ----------------------------------------------------------------------
# 3) Result screen
# ----------------------------------------------------------------------
def print_result(system: "InteractiveExpertSystem") -> None:
    """Shows the final style nicely: name, description and score chart."""
    name, description = STYLE_INFO[system.final_style]
    print()
    print_line("*")
    print(bold(magenta("YOUR STYLE RESULT".center(WIDTH))))
    print_line("*")
    print(bold(green(f"You are: {name.upper()}".center(WIDTH))))
    print()
    print(description)
    print()

    print(bold("Score per style:"))
    top = max(system.style_scores.values()) or 1
    for style, score in sorted(system.style_scores.items(), key=lambda x: -x[1]):
        bar = "#" * round(15 * score / top)
        line = f"  {InteractiveExpertSystem.STYLE_NAMES[style]:<11} {bar:<15} {score}"
        print(green(line) if style == system.final_style else line)
    print_line("*")


# ----------------------------------------------------------------------
# 4) Main interactive session
# ----------------------------------------------------------------------
def run_quiz() -> "InteractiveExpertSystem":
    """Runs one full quiz: collect facts -> infer -> show result."""
    system = InteractiveExpertSystem()        # fresh working memory each run
    total = len(system.questions)

    for number, q in enumerate(system.questions, start=1):
        fact = ask_question(q, number, total)
        system.facts.add(fact)                # store the fact in working memory
        system.asked_questions.add(q["question"])

    system.infer()                            # forward chaining + conflict resolution
    print_result(system)

    if ask_yes_no("\nWould you like to see the explanation?"):
        system.explain()
    return system


def main() -> None:
    """Program entry point with graceful exception handling."""
    try:
        print_banner()
        while True:
            run_quiz()
            if not ask_yes_no("\nTake the quiz again?"):
                break
        print(cyan("\nThanks for using Style Aura. Stay stylish!\n"))

    except KeyboardInterrupt:
        # Ctrl+C -> tidy message instead of a traceback
        print(yellow("\n\n[!] Program interrupted by the user (Ctrl+C)."))
        print(cyan("    Goodbye! Come back any time to find your style.\n"))
    except EOFError:
        # Input stream closed (Ctrl+D / Ctrl+Z, or piped input ran out)
        print(yellow("\n\n[!] Input was closed unexpectedly."))
        print(cyan("    Goodbye!\n"))
    except Exception as error:               # last safety net
        print(red(f"\n[X] An unexpected error occurred: {error}"))
        print("    Please restart the program.\n")


# ----------------------------------------------------------------------
# 5) Test scenarios (QA)
# ----------------------------------------------------------------------
def run_test(title: str, goal: str, inputs: list, expected_style: str) -> bool:
    """Feeds a scripted list of keystrokes to the real quiz (so the
    screenshot looks exactly like a real run), then checks the result.
    Typed answers are echoed on screen so the test run is readable."""
    print()
    print_line("#")
    print(bold(f"TEST: {title}"))
    print(f"Goal: {goal}")
    print(f"Expected style: {STYLE_INFO[expected_style][0]}")
    print_line("#")

    feed = iter(inputs)
    real_input = builtins.input

    def fake_input(prompt: str = "") -> str:
        value = next(feed)
        print(f"{prompt}{value}")          # echo what the 'user' typed
        return value

    builtins.input = fake_input
    try:
        system = InteractiveExpertSystem()
        total = len(system.questions)
        for number, q in enumerate(system.questions, start=1):
            system.facts.add(ask_question(q, number, total))
        system.infer()
    finally:
        builtins.input = real_input        # always restore the real input()

    print_result(system)
    system.explain()

    passed = system.final_style == expected_style
    status = green("PASS") if passed else red("FAIL")
    print(bold(f"TEST RESULT: {status}  "
               f"(expected {STYLE_INFO[expected_style][0]}, "
               f"got {STYLE_INFO[system.final_style][0]})\n"))
    return passed


def run_all_tests() -> None:
    """Three test scenarios: clear style, mixed styles, invalid input."""
    results = []

    # Scenario 1: every answer points to ONE style (Old Money) -> all B
    results.append(run_test(
        "Scenario 1 - Clear single style (Old Money)",
        "All answers belong to Old Money; the result must be Old Money.",
        ["B"] * 10,
        "style_old_money"))

    # Scenario 2: answers mixed between TWO styles (Old Money vs Y2K)
    # -> conflict resolution must pick one winner
    results.append(run_test(
        "Scenario 2 - Mixed styles (Old Money vs Y2K)",
        "Answers are split between two styles; conflict resolution "
        "must choose one winner and explain why.",
        list("BBBBAAAAAA"),   # first 4 answers Old Money, last 6 Y2K
        "style_y2k"))

    # Scenario 3: invalid inputs first, then valid answers
    invalid_then_valid = []
    for i in range(10):
        if i == 0:
            invalid_then_valid += ["Z", "7", "", "   ", "AB", "C"]   # 5 bad, then C
        elif i == 4:
            invalid_then_valid += ["!", "C"]
        else:
            invalid_then_valid += ["C"]
    results.append(run_test(
        "Scenario 3 - Invalid inputs (Z, 7, empty, spaces, AB, !)",
        "The program must warn, re-ask the same question and never "
        "crash. After valid answers the result is Emo.",
        invalid_then_valid,
        "style_emo"))

    print_line("=")
    print(bold(f"SUMMARY: {sum(results)}/{len(results)} test scenarios passed"))
    print_line("=")

# ----------------------------------------------------------------------
# Program menu
# ----------------------------------------------------------------------
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1].lower() == "test":
        run_all_tests()          # python style_aura_expert_system.py test
    else:
        main()                   # python style_aura_expert_system.py