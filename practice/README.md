# Can you trust a calendar?

[По-русски](README.ru.md) · [Open in Colab](https://colab.research.google.com/github/porfiriy/kipri-research/blob/main/practice/challenges.ipynb) · [Download the student notebook](https://raw.githubusercontent.com/porfiriy/kipri-research/main/practice/challenges.ipynb)

A calendar can keep every date and still change the alarm. Can your tests catch it? Try three independent Python functions, then challenge a classmate to break one of your solutions. The notebook contains the prompts, starter functions and 23 checks. It has no solutions or network calls. Each exercise runs on its own in Jupyter with Python 3.10+ and the standard library.

| Time | Your task | A question to answer first | Research |
|---|---|---|---|
| 8 min | Compare alarm fields | What if both fields are missing? | [Five import cases](https://kiprihub.com/en/research/ics-reminders) |
| 12 min | Advance a date by two months | What happens to January 31 in 2100? | [400 years of dates](https://kiprihub.com/en/research/calendar-400-years) |
| 20 min | Decide whether a weekend is free | What if a Friday shift finishes at midnight? | [Eight rotations](https://kiprihub.com/en/research/shift-patterns) |

## For instructors

Give students only the student notebook above. Budget five more minutes for discussion. Ask pairs to predict, implement, then design a counterexample. Swap roles at each exercise. For a short session use exercise 2 alone with the two January examples.

| Checkpoint | Common mistake | Follow-up |
|---|---|---|
| 1 | Checking for missing input before checking equality | Compare two absent fields. Does identical text prove delivery? |
| 2 | Remembering the original day after clipping | Compare January 29 in 2000 and 2100. Explain why the century matters. |
| 3 | Checking shift starts only | Compare a Friday 08:00 shift lasting 16 hours with one lasting 24 hours. |

**Score each exercise out of five.** Give two points for the correct rule, one for the tricky boundary, one for an extra failing example against a plausible bug and one for explaining the limits of the result. Passing every provided check alone earns at most three.

[Reference functions](solutions.py) · [CSV checks](check.py) · [Worked examples](../calendar-lab.ipynb)

From the repository root, run `python3 practice/check.py` for the reference functions. To check your own implementation, copy the three functions and their imports into `practice/answers.py` and run `python3 practice/check.py --answers`. Only run code you trust. Keep private work outside version control.

The full check compares 15 observed trigger pairs, 146,097 dates and 1,410 annual totals. The notebook also includes synthetic edge cases. Annual totals alone can hide errors that cancel. The rotations are simulations. The alarm data describe saved or exported fields in khal 0.14.1 and calcurse 4.8.1. No phone delivery was measured.

## Reuse

Suggested credit for a handout: [KIPRI Hub, *Can you trust a calendar?*](https://github.com/porfiriy/kipri-research/tree/main/practice), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Describe any edits and cite the relevant dataset. Python code is [MIT](../LICENSE-MIT). [Alarms](https://doi.org/10.5281/zenodo.25482668) · [Dates](https://doi.org/10.5281/zenodo.25482588) · [Shifts](https://doi.org/10.5281/zenodo.25482608).

Prepared with assistance from OpenAI Codex. The checks use version 1.0.0 of the datasets.
