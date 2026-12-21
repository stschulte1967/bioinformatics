# Bioinformatics Algorithms: starter kit

Cogniterra gives you a single box to paste your code into, but that is no reason
to write your whole solution in one file. Keep your reusable functions in the
`lib` folder and import them the way you would in any project, so the
`PatternCount` you write in Chapter 1 is still there when you need it in
Chapter 9. When your tests pass, run `bioinfo submit` and it will gather up
everything your solution depends on into one block and copy it to your
clipboard, ready to paste. It is exactly the code you just tested, so nothing
gets lost on the way over.

## What you need

Python 3.8 or newer, to run the `bioinfo` tool itself. If you are solving
problems in a compiled language you will also need its compiler, the same one
you would use for any other project.

## Getting started

    python3 bioinfo list --chapter 1
    python3 bioinfo new ch01_1-2-6_PatternCount
    python3 bioinfo test ch01_1-2-6_PatternCount

The first command shows you the problems. The second writes a starter file into
`solutions/` with the function you need to fill in. The third runs your code
against every test dataset for that problem and shows you what happened.

Add `--lang` to work in another language, and run `python3 bioinfo new --help`
to see which ones this problem offers. Python is the default.

You can shorten a problem name to anything unambiguous, so
`python3 bioinfo test PatternCount` does the same thing as typing it out.

## Sharing code between problems

Anything you put in `lib/` can be imported from any solution:

    # lib/strings.py
    def occurrences(text: str, pattern: str) -> list[int]:
        ...

    # solutions/ch01_1-2-6_PatternCount.py
    from lib.strings import occurrences

    def pattern_count(text: str, pattern: str) -> int:
        return len(occurrences(text, pattern))

`bioinfo submit` follows those imports and inlines what it finds, so you paste
one self-contained block. The other languages work the same way with their own
conventions. `lib/README.md` shows what each one expects.

## About the results

The kit tells you whether your output matches the expected answer for each test
dataset. That is a useful signal but it is not the grade.

Some problems accept more than one correct answer. Any optimal alignment, any
valid Eulerian cycle, any set of centers within tolerance. For those, your
output can differ from the expected answer and still be completely right, so the
kit shows you both and lets you judge. Cogniterra is the authority, and it
checks properly.

There is also a larger hidden dataset behind each problem on the platform. The
tests here are the small readable ones, chosen to be easy to reason about when
something goes wrong. Passing them all is a good sign, not a guarantee.

## Keeping up to date

    python3 bioinfo update

This refetches the problems and leaves your `lib/` and `solutions/` alone.

## Where things live

    bioinfo          the tool
    lib/             your reusable code, shared across every problem
    solutions/       one file per problem you attempt
    problems/        starter code, test datasets, per language
