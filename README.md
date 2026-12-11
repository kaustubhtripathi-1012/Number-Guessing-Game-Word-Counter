# Number-Guessing-Game-Word-Counter

A terminal-based Python project combining a **Number Guessing Game** and a **Word Frequency Counter** behind a simple menu.

## Project Requirements

- **Random library integration**: Picks a secret number between `1` and `100` once per round using `random.randint(1, 100)`.
- **Attempt counter & scoring system**: Gives up to 10 attempts per round, starting at `100` points and subtracting `10` points for each wrong guess, while tracking your best score across replays.
- **Text file reading and word frequency analysis**: Reads a UTF-8 text file safely with a `with` block, handles missing files (`FileNotFoundError`), lowercases text, strips punctuation with `str.translate`, and counts word frequencies using `collections.Counter`.

## Expected Outcome

Understand loops, the `random` module, and basic string manipulation in Python.

## Files

- `main.py` — Main program with the interactive menu, guessing game, and word counter.
- `sample.txt` — Sample text file for testing the word counter.

## How to Run

```bash
python main.py
```

Choose from the menu:
1. **Play Number Guessing Game** — Guess the number between 1 and 100 within 10 attempts.
2. **Count Words in a File** — Enter a file name (or press Enter for `sample.txt`) to see total words, unique words, and the top 10 most common words. *(Note: common words such as `the` and `and` naturally appear near the top.)*
3. **Quit** — Exit the program.
