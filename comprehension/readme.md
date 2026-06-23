# List Comprehension

When you want to loop (or iterate) over a list of items, you can use a much simpler and more compact syntax rather than traditional looping.
list comprehensions are a powerful feature in Python that allow you to do this in a much more concise way.

The List Comprehension syntax would be like this:

```python
list_name = [expression for item in iterable]
```

- `listName`: List comprehension will make and return a new list for us.
- `expression`: The expression that will be evaluated for each item in the iterable.
- `item`: The item in the iterable.
- `iterable`: The iterable that we want to loop over.

Just like in a traditional `for` loop, the new syntax will iterate over our iterable (which could be a list, tuple, etc.), select each `item` one by one, depending on what its `expression` wants. Look at the following example:

```python
numbers = [x for x in range(3)]
print(numbers)

# the output is:
# [0, 1, 2]
```

Now imagine you want to make your sad list to a happy list by replacing its sadness. You can use the normal syntax of `for` loop:

```python
sad_list = ["sadness", "sadness", "happiness"]
happy_list = []

for item in sad_list:
    if item == "sadness":
        happy_list.append("happiness")
    else:
        happy_list.append(item)

print(happy_list)

# the output is:
# ['happiness', 'happiness', 'happiness']
```

Or you can use the list comprehension syntax to iterate over your `sad_list` much more concisely:

```python
sad_list = ["sadness", "sadness", "happiness"]

happy_list = ["happiness" if x == "sadness" else x for x in sad_list]

print(happy_list)

# the output is:
# ['happiness', 'happiness', 'happiness']
```

You can also do more things than these. You can filter your iterable by using this syntax. Let's filter our `sad_list` on the "happiness":

```python
sad_list = ["sadness", "sadness", "happiness"]

happy_list = [x for x in sad_list if "happiness" in x]

print(happy_list)

# the output is:
# ['happiness']
```

## Assignment

Let's count how many users are using Arch Linux by filtering the `list_of_users_os` using `List Comprehension` syntax.
