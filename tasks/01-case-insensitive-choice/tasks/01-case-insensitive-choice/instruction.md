# Task 1: Case-Insensitive Choice

## Problem
Currently, `click.Choice` is case-sensitive.
If choices are `["Apple", "Banana"]`, typing `apple` fails.

## Your Task
Add support for case-insensitive matching in `click.Choice`.

Add a new parameter:
```python
click.Choice(["Apple", "Banana"], case_sensitive=False)
