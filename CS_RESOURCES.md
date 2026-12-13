# Computer Science Student Resource Guide

A curated, practical starting point for university students and independent learners. The focus is on resources with substantial free learning material, exercises, or project work rather than paid certificates. Some platforms require an account or charge for optional certificates, hosting, or extra services.

**Start here:** If you are new to programming, choose CS50x or CS50P, then learn Git and the command line. Do not try to complete every resource at once.

## Contents

- [Complete curricula](#complete-curricula)
- [Programming fundamentals](#programming-fundamentals)
- [Developer tools](#developer-tools)
- [Mathematics and algorithms](#mathematics-and-algorithms)
- [Computer systems and networking](#computer-systems-and-networking)
- [Databases](#databases)
- [Web development](#web-development)
- [Artificial intelligence](#artificial-intelligence)
- [Practice roadmap](#practice-roadmap)
- [Contributing](#contributing)

## Complete curricula

| Resource | Best for | How to use it |
| --- | --- | --- |
| [OSSU Computer Science](https://github.com/ossu/computer-science) | A degree-style self-study path | Follow prerequisites and select courses that complement your university modules. |
| [Teach Yourself Computer Science](https://teachyourselfcs.com/) | Strengthening CS fundamentals | Use its subject-specific book and lecture recommendations after learning basic programming. |

## Programming fundamentals

| Resource | Level | What to learn |
| --- | --- | --- |
| [Harvard CS50x](https://cs50.harvard.edu/x/) | Beginner | C, memory, algorithms, Python, SQL and web basics. Complete the problem sets. |
| [Harvard CS50P](https://cs50.harvard.edu/python/) | Beginner | Python, exceptions, testing, files and object-oriented programming. A gentler Python-first alternative to CS50x. |
| [Official Python tutorial](https://docs.python.org/3/tutorial/) | Some programming experience | Python syntax, collections, modules and classes. Use as a reference while building projects. |
| [Exercism](https://exercism.org/) | Beginner–intermediate | Practice C, Python or another language with small test-driven exercises. |

**Build:** A command-line expense tracker that reads and writes CSV files. Then implement a stack and linked list in C, checking empty and full cases.

## Developer tools

| Resource | Best for |
| --- | --- |
| [MIT Missing Semester](https://missing.csail.mit.edu/) | Shell commands, Git, debugging and developer workflows. |
| [Pro Git](https://git-scm.com/book/en/v2) | Understanding commits, branches, merges and remotes. Available in several languages, including French. |

**Build:** Put a small project in Git, create a feature branch, add tests, and merge it after reviewing the diff. Never commit credentials or API keys.

## Mathematics and algorithms

| Resource | Level | What to learn |
| --- | --- | --- |
| [MIT Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) | Undergraduate | Logic, proofs, discrete mathematics and probability. |
| [Open Data Structures](https://opendatastructures.org/) | Intermediate | Lists, stacks, queues, hash tables, trees, graphs and complexity. |
| [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) | Intermediate | Algorithm analysis, sorting, graph algorithms and dynamic programming, with assignments and practice problems. |
| [CSES Problem Set](https://cses.fi/problemset/) | Beginner–advanced | Practice problem solving; start with introductory problems before sorting, searching and graphs. |

**Build:** Implement binary search, merge sort and breadth-first search. Explain their time and space complexity and test boundary cases.

## Computer systems and networking

| Resource | Level | What to learn |
| --- | --- | --- |
| [Nand2Tetris](https://www.nand2tetris.org/) | Intermediate | Build a computer from basic logic gates up through software abstractions using guided projects. |
| [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) | Intermediate | Processes, memory, concurrency, scheduling and storage. Free online textbook. |
| [Beej's Guide to Network Programming](https://www.beej.us/guide/bgnet/) | Intermediate | TCP/UDP sockets and network programming in C. |

**Build:** Create a small TCP client and server on localhost. Learn to handle connections, errors and message boundaries. Do not expose the server publicly until you understand its security implications.

## Databases

| Resource | Level | What to learn |
| --- | --- | --- |
| [SQLBolt](https://sqlbolt.com/) | Beginner | SELECT, filtering, JOINs, aggregates and data modification through interactive exercises. |

**Build:** Model a library database with books, members and loans. Choose primary and foreign keys, normalize the tables, insert sample records, and write queries for overdue loans. Use SQLite locally to avoid needing a database server.

## Web development

| Resource | Level | What to learn |
| --- | --- | --- |
| [MDN Learn Web Development](https://developer.mozilla.org/en-US/docs/Learn_web_development) | Beginner–intermediate | HTML, CSS, JavaScript, accessibility and browser fundamentals. |
| [The Odin Project](https://www.theodinproject.com/) | Beginner–intermediate | Full-stack development through a structured, project-based curriculum. |

**Build:** A student revision dashboard with a form, filters and persistent local storage. Add accessible labels and validate user input.

## Artificial intelligence

| Resource | Level | What to learn |
| --- | --- | --- |
| [fast.ai Practical Deep Learning for Coders](https://course.fast.ai/) | Intermediate | Practical model training and evaluation, neural networks and deployment. Learn Python first. |

**Before starting:** Review vectors, matrices, derivatives, probability and basic statistics. Use small datasets if hardware is limited. Cloud computing or deployment may have costs.

**Build:** Train a simple classifier on a public dataset, hold out test data, report evaluation metrics, and document limitations. Avoid claiming performance on data you have not tested.

## Practice roadmap

This is a suggested 12-week starter plan, not a replacement for a full CS degree. Adjust it to your experience and available hours.

| Weeks | Focus | Deliverable |
| --- | --- | --- |
| 1–2 | Programming basics (CS50x or CS50P) | Working CLI program with input validation |
| 3–4 | Git, debugging and tests | Public or private Git repository with tests |
| 5–6 | Data structures and discrete math | Stack, queue and linked-list implementations |
| 7–8 | Algorithms and complexity | Five to ten solved practice problems with explanations |
| 9–10 | Relational databases and SQL | Small normalized database with queries |
| 11–12 | Choose systems, web or AI | One small documented project with a working demo |

### A repeatable 45-minute study session

- 10 min: recall the previous topic without notes.
- 15 min: study one concept or worked example.
- 15 min: solve an exercise without copying the solution.
- 5 min: record mistakes and a concrete next step.

Use the [revision planner](revision_planner.py) in this repository to prioritize topics and the [grade calculator](grade_calculator.py) to track weighted results.

### Use AI as a tutor, not a substitute for understanding

1. Attempt exercises yourself before asking for help.
2. Ask for hints or explanations before complete solutions.
3. Run tests and check official documentation.
4. Be able to explain and modify the code independently.
5. Follow your institution's academic integrity rules.

## Contributing

Suggestions for high-quality, freely accessible resources are welcome. Open an issue or pull request with the resource title, official URL, intended audience, prerequisites and a short explanation of its value. Prefer original course pages or official documentation; avoid unauthorized copies of paid books, spam and referral links.

This guide links to third-party materials; their respective licenses and terms apply. The list is not an endorsement by the linked institutions. Resource availability can change.

Initial curation: December 2026. Created with AI assistance.
