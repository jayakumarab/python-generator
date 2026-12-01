# python-generator

# Python Generators – Complete Notes

## 1. What is a Generator?

A generator is a special type of function that produces values one at a time using the `yield` keyword.

**Tamil:** Generator என்பது எல்லா values-ஐயும் ஒரே நேரத்தில் கொடுக்காமல், ஒவ்வொரு value-ஆக உருவாக்கிக் கொடுக்கும் special function.

### Why do we use Generators?

- Save memory.
- Process large amounts of data.
- Generate values when needed.
- Read large files line by line.
- Efficient data processing.

---

## 2. Normal Function vs Generator

### Normal Function – Using `return`

```python
def numbers():
    return 10
    return 20
    return 30

result = numbers()

print(result)
```

**Output:**

```text
10
```

**Explanation:**

- `return` sends a result back.
- Once `return` executes, the function stops.
- The next return statements are not executed.

### Generator Function – Using `yield`

```python
def numbers():
    yield 10
    yield 20
    yield 30

result = numbers()

print(next(result))
print(next(result))
print(next(result))
```

**Output:**

```text
10
20
30
```

**Explanation:**

- `yield` produces a value.
- It pauses the function.
- It remembers the function's current state.
- It continues from where it paused when the next value is requested.

---

## 3. What is `yield`?

`yield` is a keyword used inside a generator function.

### Main purposes

1. Produces a value.
2. Pauses the function.
3. Remembers its current state.
4. Resumes execution when requested again.

**Tamil:** `yield` ஒரு value-ஐ கொடுத்துவிட்டு function-ஐ pause செய்யும். அடுத்த value கேட்கும்போது மீண்டும் தொடரும்.

### Example

```python
def my_generator():
    yield "Apple"
    yield "Banana"
    yield "Orange"

result = my_generator()

print(next(result))
print(next(result))
print(next(result))
```

**Output:**

```text
Apple
Banana
Orange
```

---

## 4. What is `next()`?

`next()` retrieves the next value from a generator or iterator.

### Example

```python
def numbers():
    yield 10
    yield 20
    yield 30

result = numbers()

print(next(result))
print(next(result))
print(next(result))
```

**Output:**

```text
10
20
30
```

If you call `next()` after all values are exhausted, Python raises `StopIteration`.

---

## 5. Using a For Loop with Generators

We do not always need to use `next()`.

A `for` loop automatically gets the next value until the generator finishes.

```python
def numbers():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

for num in numbers():
    print(num)
```

**Output:**

```text
1
2
3
4
5
```

---

## 6. List vs Generator

### List Example

```python
numbers = [1, 2, 3, 4, 5]

print(numbers)
```

A list stores all its elements in memory.

### Generator Example

```python
def numbers():
    for i in range(1, 6):
        yield i

result = numbers()

for num in result:
    print(num)
```

A generator produces values one at a time.

### Difference

| List | Generator |
|---|---|
| Stores all values | Produces values when requested |
| Uses memory for stored elements | Usually memory-efficient |
| Supports indexing | Does not support direct indexing |
| Can be iterated repeatedly | A generator is generally exhausted after one iteration |
| Created using `[]` | Commonly created using `yield` |

---

## 7. Practical Example – Even Numbers

```python
def even_numbers(limit):

    for num in range(1, limit + 1):

        if num % 2 == 0:
            yield num


for value in even_numbers(10):
    print(value)
```

**Output:**

```text
2
4
6
8
10
```

### Explanation

- `range()` generates numbers.
- `% 2 == 0` checks whether a number is even.
- `yield` produces each even number.
- `for` loop retrieves the generated values.

---

## 8. Generator for Reading Large Files

Generators are useful for reading large files one line at a time.

```python
def read_file(filename):

    with open(filename, "r") as file:

        for line in file:
            yield line


for line in read_file("students.txt"):
    print(line)
```

**Explanation:**

- Opens the file.
- Reads one line at a time.
- `yield` produces each line.
- Avoids loading the entire file into memory at once.

---

## 9. Generator Expression

Python also supports generator expressions.

### List Comprehension

```python
numbers = [x * x for x in range(1, 6)]

print(numbers)
```

Output:

```text
[1, 4, 9, 16, 25]
```

### Generator Expression

```python
numbers = (x * x for x in range(1, 6))

for num in numbers:
    print(num)
```

Output:

```text
1
4
9
16
25
```

**Difference:**

- List comprehension uses square brackets `[]`.
- Generator expression uses parentheses `()`.

---

## 10. Important Terms

| Term | Meaning |
|---|---|
| Generator | Produces values one at a time |
| `yield` | Produces a value and pauses |
| `next()` | Retrieves the next value |
| `StopIteration` | Indicates no more values |
| Generator expression | Creates a generator using parentheses |
| Lazy evaluation | Produces values only when requested |

---

## 11. Advantages of Generators

1. Memory-efficient.
2. Useful for large datasets.
3. Produces values only when needed.
4. Supports processing data one item at a time.
5. Useful for file handling and data streams.

---

## 12. Interview Questions

**Q1. What is a generator in Python?**

A generator is a special function that produces values one at a time using `yield`.

**Q2. What is the difference between `return` and `yield`?**

- `return` exits the function.
- `yield` pauses the function and resumes later.

**Q3. What is `next()`?**

It retrieves the next value from a generator or iterator.

**Q4. What is `StopIteration`?**

It indicates that an iterator or generator has no more values.

**Q5. Why are generators memory-efficient?**

They produce values when requested instead of storing all values at once.

**Q6. Can we use a for loop with generators?**

Yes. A for loop automatically retrieves values until the generator is exhausted.

**Q7. What is a generator expression?**

It creates a generator using parentheses instead of square brackets.

---

## 13. Practical Task

Create a file named `generator_practice.py`.

### Task 1

Create a generator function that produces numbers from 1 to 10.

Expected output:

```text
1
2
3
4
5
6
7
8
9
10
```

### Task 2

Create a generator that produces only odd numbers between 1 and 20.

Expected output:

```text
1
3
5
7
9
11
13
15
17
19
```

### Task 3

Create a generator that produces the multiplication table of 5.

Expected output:

```text
5
10
15
20
25
30
35
40
45
50
```

---

## 14. Quick Revision

Remember these important points:

- Generator = Produces values one at a time.
- `yield` = Produces a value and pauses execution.
- `next()` = Gets the next value.
- `StopIteration` = No more values.
- Generator expression = Uses parentheses `()`.
- Generators = Useful for memory-efficient processing.

**Next Topic:** Python Iterators (`iter()` and `next()`).