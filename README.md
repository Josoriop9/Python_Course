# Python Course

My Python course, organized by topic and based on CS50P (Harvard, *Introduction to Programming with Python*).

Official CS50P site: https://cs50.harvard.edu/python

## How it's organized

Each topic has its own folder with:
- `lesson.py`: the theory, to read and run.
- `exercises.py`: my exercises, topic by topic, with tests that print `True` or `False`.
- `practice_*.py`, `capstone_*.py`, `review.py`: extra practice.

Reviews that mix several lessons live in `reviews/`.

## Topics

| # | Topic | Status |
|---|---|---|
| 01 | Python basics | ✅ |
| 02 | Conditionals | ✅ |
| 03 | Lists and loops | ✅ |
| 04 | Strings | ✅ |
| 05 | Dictionaries, tuples and sets | ✅ |
| 06 | Functions | ✅ |
| 07 | Errors and exceptions | ⏳ |
| 08 | List comprehensions | ⏳ |
| 09 | Modules and libraries | ⏳ |
| 10 | Files | ⏳ |
| 11 | Testing | ⏳ |
| 12 | Regular expressions | ⏳ |
| 13 | Classes and OOP | ⏳ |
| 14 | Final project | ⏳ |

Plus `leetcode/` for daily easy problems.

## My method
1. **Four questions before writing code:** What do I have? What do I want? How would I do it by hand? Which pattern is it?
2. **One topic at a time:** explanation, one exercise, fix it, then the next topic.
3. **Hints before answers.** Full solution only after 10+ minutes stuck.
4. **Test edge cases**, not just the example that works.
5. **Handwrite in my notebook** only what I struggle to remember.

## Log

**What I've mastered:** variables, f-strings, `//` and `%`, `if/elif/else`, lists, `for`, `while`, strings and their methods, dictionaries, `get`, tuples, sets, functions with `return`, and five patterns: counter, accumulator, champion, filter and count by key.

**Mistakes I keep making:**
- Incomplete questions: write `x % 2 == 0`, and repeat the variable on each side of `or`.
- One variable, one purpose. In dictionaries: the list you loop vs the dictionary you fill.
- `>` vs `>=`: "over" means `>`.
- Hardcoding: write rules, not answers.
- Calculating inside the loop what belongs after it.

**Phrases to remember:**
- `=` means "store here".
- The `for` goes through what you count; the `if` asks your dictionary.
- Brackets open a drawer and store in it; `.get()` only reads.
- `print` shows; `return` hands back.