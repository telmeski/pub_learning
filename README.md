# pub_learning

An early-stage collection of small, dependency-free Python tools for students. The aim is to make grade calculations and revision planning easier, while providing readable examples for learning Python.

## Tools

- **Grade calculator:** computes a weighted average out of 20 from a CSV file. It validates grades and weights.
- **Revision planner:** ranks topics using mastery (0–5), importance (1–5), and days until an exam. It suggests up to the requested number of 45-minute study sessions, skipping fully mastered topics.

## Learning resources

See [Computer Science Student Resource Guide](CS_RESOURCES.md) for curated courses, textbooks, exercises and a practical 12-week study roadmap.

## Getting started

Requires Python 3.9 or newer. No third-party dependencies.

```sh
python grade_calculator.py examples/grades.csv
python revision_planner.py examples/topics.csv --sessions 3
python -m unittest -v
```

On Windows, use `py` instead of `python` if necessary.

The included CSV data is fictional. Copy and edit it for your own needs. Do not publish private grades or other personal data.

The weighted average is `sum(grade * weight) / sum(weight)`. The revision priority is `(5 - mastery) * importance / (days_until_exam + 1)`. The latter is a simple heuristic, not a scientifically validated study model. Use unique topic names in the input CSV.

## Project status and contributions

This is a starter project created with AI assistance. Feedback, bug reports, tests, and improvements are welcome. Please include an example that reproduces any bug. Potential future improvements include a graphical interface and customizable revision scoring.

## License

MIT (see LICENSE in the repository).
