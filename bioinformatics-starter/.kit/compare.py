"""Compare a learner's output to the expected answer without a grader.

Cogniterra's checkers know what each problem allows: this list may come in any
order, that score may be off by a rounding step, any optimal alignment counts.
The kit does not ship those checkers, so instead it tries a short ladder of
increasingly forgiving comparisons and reports which rung it landed on. Saying
"the same, ignoring order" is more useful to a learner than a bare "wrong", and
more honest than pretending to grade.

The ladder can accept an answer the platform would reject, for instance when a
problem really does require a particular order. That is the safer mistake: the
kit is explicitly not the authority, and every rung except the first is
reported, so a learner can see the difference and judge it.
"""
from __future__ import annotations

from typing import List, Tuple

EXACT = "exact"
LINE_ORDER = "line order"
TOKEN_ORDER = "token order"
ROUNDING = "rounding"
DIFFERENT = "different"

NUMERIC_TOLERANCE = 1e-3

EXPLANATION = {
    EXACT: "",
    LINE_ORDER: "the same lines, in a different order",
    TOKEN_ORDER: "the same values, in a different order",
    ROUNDING: "the same numbers, printed to different precision",
    DIFFERENT: "",
}


def normalise(text: str) -> str:
    lines: List[str] = []
    for line in text.strip().splitlines():
        lines.append(line.rstrip())
    return "\n".join(lines)


def sorted_lines(text: str) -> List[str]:
    lines: List[str] = []
    for line in text.strip().splitlines():
        stripped = line.strip()
        if stripped:
            lines.append(stripped)
    lines.sort()
    return lines


def sorted_tokens(text: str) -> List[str]:
    tokens = text.split()
    tokens.sort()
    return tokens


def numbers_close(left: str, right: str) -> bool:
    """True when both sides are the same numbers, allowing for printed precision."""
    left_tokens = left.split()
    right_tokens = right.split()
    if len(left_tokens) != len(right_tokens):
        return False
    saw_number = False
    for index in range(len(left_tokens)):
        one = left_tokens[index]
        other = right_tokens[index]
        if one == other:
            continue
        try:
            difference = abs(float(one) - float(other))
        except ValueError:
            return False
        if difference > NUMERIC_TOLERANCE:
            return False
        saw_number = True
    return saw_number


def compare(output: str, expected: str) -> Tuple[str, str]:
    """Return (rung, explanation). Rung is one of the constants above."""
    if normalise(output) == normalise(expected):
        return (EXACT, "")
    if sorted_lines(output) == sorted_lines(expected):
        return (LINE_ORDER, EXPLANATION[LINE_ORDER])
    if sorted_tokens(output) == sorted_tokens(expected):
        return (TOKEN_ORDER, EXPLANATION[TOKEN_ORDER])
    if numbers_close(output, expected):
        return (ROUNDING, EXPLANATION[ROUNDING])
    return (DIFFERENT, "")
