# Enumerate

When looping over a list, there are many times you need to know both the **item** itself and its **index** (its position in the list).

You might be tempted to do this using `range()` and `len()`:

```python
enemies = ["goblin", "orc", "dragon"]

for i in range(len(enemies)):
  print(f"Enemy #{i}: {enemies[i]}")

# the output is:
# Enemy #0: goblin
# Enemy #1: orc
# Enemy #2: dragon
```

While this works, it is considered **"un-Pythonic"**. It's clunky to read, annoying to write, and frankly, we are better wizards than that.
Python gives us a powerful built-in spell called `enumerate()` that handles this elegantly.

Let's look at **enumerate()** details:

```python
index, value = enumerate(iterable, start=0)
```

- `index`, `value`: The enumerate() function returns two variables for each iteration: the index and the item itself.
- `iterable`: The iterable that we want to loop over.
- `start`: It represents the starting index of the iterable. It's optional and its default value is 0.

Let's see which enemies we have on the way to our imaginary princess castle using the **enumerate()** function:

```python
enemies = ["goblin", "orc", "dragon"]

for i, enemy in enumerate(enemies):
  print(f"Enemy #{i}: {enemy}")

# the output is:
# Enemy #0: goblin
# Enemy #1: orc
# Enemy #2: dragon
```

Now we have much more readable code. We can clearly see which enemy we are going to take down on each level. But shouldn't we start on level 1 rather than level 0?

## The `start` Parameter

By default, enumerate() starts counting at 0. However, you can easily change this by passing the **start** parameter. This is incredibly useful for displaying human-readable lists that should start at 1.

```python
enemies = ["goblin", "orc", "dragon"]

for i, enemy in enumerate(enemies, start=1):
  print(f"Enemy #{i}: {enemy}")

# the output is:
# Enemy #1: goblin
# Enemy #2: orc
# Enemy #3: dragon
```

## Manual Iteration

You can also use the **enumerate()** function outside of a loop. You can iterate manually over your iterable with the `next()` function.

Whenever you call **enumerate()**, Python creates an **iterator**. An iterator keeps track of its current state. Every time you call **next()**, it hands you the next item and moves forward. Once an item is consumed, it cannot be pulled again.

Imagine you have an iterable which comes from reading a CSV file line by line. We want to separate the header from the actual data logs:

```python
# Each index represents a line in the CSV file
lines = ["Title,Author", "Dune,Frank Herbert", "1984,George Orwell"]
iterator = enumerate(lines)

# Grab the header manually
header_index, header_row = next(iterator)
print(f"Header found at index {header_index}: {header_row}")

# The loop automatically picks up exactly where next() left off!
for i, data_row in iterator:
    print(f"Processing row {i}: {data_row}")
```

## Assignment

Let's format a game's leaderboard! We have a list of player usernames, ordered from highest score to lowest score.

Complete the `get_leaderboard` function. It should take a list of strings (`players`) and return a new list of strings where each player's name is formatted with their rank. Ranks should start at `1`.

For example, if the input is ["Alice", "Bob"], the returned list should be ["1.Alice", "2.Bob"].
