# Coding guide

1. Use Python only, with a text menu. Save all data in one JSON file.
2. Put the code in `conference_app/`. Each person writes their own stories (see [planning.md](planning.md)).
3. Only `menu.py` uses `input()` and `print()`. Other functions take values and return a result.
4. Write `pytest` tests for every function in the `tests/` folder.
5. For each story: make a branch from its GitHub issue, write the code and tests, then commit with the issue number (for example `#8 Check abstract length`).
6. Open a pull request. Another member reviews and merges it. Do not delete the branch.

Run the program with `python main.py` and the tests with `python -m pytest`.
