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

Excellent! Let's move to the next Python topic. 🚀

# **Python Context Managers**

## **1. What is a Context Manager?**

A **Context Manager** helps us manage resources automatically.

For example:

- Opening and closing files.
- Managing database connections.
- Managing resources safely.

**Tamil:** Context Manager என்பது ஒரு resource-ஐ open செய்து, வேலை முடிந்ததும் automatically close செய்ய உதவும்.

## **2. Why do we need it?**

Without a context manager:

```
file = open("data.txt", "w")file.write("Hello Python")file.close()
```

We must remember to close the file manually.

If we forget, the file may remain open.

## **3. Using&#x20;**`with`**&#x20;statement**

Python provides the `with` statement to manage resources.

```
with open("data.txt", "w") as file:    file.write("Hello Python")
```

**Explanation:**

1. `with` – starts the context manager.
2. `open()` – opens the file.
3. `as file` – stores the opened file in the variable `file`.
4. `write()` – writes data into the file.
5. When the block finishes, Python automatically closes the file.

**Tamil:** `with` block முடிந்ததும் file automatically close ஆகிவிடும்.

## **4. Check whether the file is closed**

```
with open("data.txt", "w") as file:    file.write("Hello Python")print(file.closed)
```

**Output:**

```
True
```

`True` means the file is closed.

## **5. Custom Context Manager**

We can also create our own context manager using a class.

Two important methods:

- `__enter__()` – runs when entering the `with` block.
- `__exit__()` – runs when leaving the `with` block.

```
class MyContext:    def __enter__(self):        print("Entering context")        return self    def __exit__(self, exc_type, exc_value, traceback):        print("Exiting context")with MyContext():    print("Inside context")
```

**Output:**

```
Entering context
Inside context
Exiting context
```

### **Remember**

| Method        | Purpose                         |
| ------------- | ------------------------------- |
| `__enter__()` | Starts the context              |
| `__exit__()`  | Cleans up when the context ends |
| `with`        | Uses the context manager        |

## **6. Practical task**

Create a file named `student.txt`.

1. Open it using `with`.
2. Write your name.
3. Write your course.
4. Close automatically.
5. Print whether the file is closed.

## **7. Interview question**

**Q: Why do we use the&#x20;**`with`**&#x20;statement in Python?**

Answer: We use the `with` statement to manage resources automatically. It ensures that resources like files are properly closed after use, even if an error occurs inside the block.

**Next topic:** Python Multithreading and Multiprocessing.

Great! 🚀 Let's learn another important Python topic.

# **Python Multithreading**

## **1. What is Multithreading?**

**Multithreading** means running multiple threads within a single program.

A thread is a small unit of execution.

**Tamil:** ஒரே program-ல் பல வேலைகளை ஒரே நேரத்தில் முன்னேற்ற உதவுவது Multithreading.

### **Real-life example**

Imagine a program doing three tasks:

1. Downloading a file.
2. Reading data.
3. Displaying a message.

Instead of waiting for each task to finish before starting another, threads can help overlap these tasks.

## **2. Creating a Thread**

Python provides the `threading` module.

```
import threadingdef task():    print("Task is running")thread = threading.Thread(target=task)thread.start()
```

**Explanation:**

- `import threading` – imports the threading module.
- `def task()` – creates a function.
- `threading.Thread()` – creates a thread.
- `target=task` – tells the thread which function to run.
- `thread.start()` – starts the thread.

## **3. Running Multiple Threads**

```
import threadingdef task1():    print("Task 1 is running")def task2():    print("Task 2 is running")t1 = threading.Thread(target=task1)t2 = threading.Thread(target=task2)t1.start()t2.start()t1.join()t2.join()print("All tasks completed")
```

**Possible output:**

```
Task 1 is running
Task 2 is running
All tasks completed
```

The first two messages may appear in a different order.

### **What is&#x20;**`join()`**?**

`join()` makes the main program wait until that thread finishes.

**Tamil:** Thread வேலை முடியும் வரை main program காத்திருக்கும்.

## **4. Thread vs Main Program**

- Main thread: The program's main execution flow.
- Child thread: An additional thread created by your program.
- `start()`: Starts a thread.
- `join()`: Waits for a thread to finish.

## **5. Important Note**

Python threading is particularly useful for tasks that spend time waiting, such as:

- Network requests.
- File operations.
- Waiting for input/output.

For CPU-heavy calculations, Python's Global Interpreter Lock (GIL) can limit the benefit of threads in standard CPython.

## **6. Small Practice**

Create two functions:

- `download_file()` → print `"Downloading file"`
- `send_message()` → print `"Sending message"`

Run both functions using separate threads.

## **7. Quick Quiz**

**Which method starts a new thread?**

`start()`

`join()`

`close()`

`run()`

Check answer

**Correct! 🎉&#x20;**`start()`**&#x20;starts a new thread.**

**Next topic:** Python Multiprocessing — running processes independently.

Excellent! Your next topic is **Python Multiprocessing**. 🚀

# **1. What is Multiprocessing?**

**Multiprocessing** means running multiple processes independently.

A process is an executing program with its own memory space.

**Tamil:** ஒரே நேரத்தில் பல independent processes மூலம் வேலைகளைச் செய்வது Multiprocessing.

### **Real-life example**

Imagine you have three independent tasks:

- Process 1: Calculate numbers.
- Process 2: Read a file.
- Process 3: Process data.

Multiprocessing allows these tasks to run in separate processes.

# **2. Import multiprocessing**

Python provides a built-in `multiprocessing` module.

```
import multiprocessing
```

# **3. Create a Process**

```
import multiprocessingdef task():    print("Task is running")process = multiprocessing.Process(target=task)process.start()process.join()print("Main process completed")
```

**Explanation:**

1. `import multiprocessing` – imports the module.
2. `def task()` – creates a function.
3. `Process()` – creates a separate process.
4. `target=task` – specifies the function to execute.
5. `start()` – starts the process.
6. `join()` – waits until the process finishes.

# **4. Run Multiple Processes**

```
import multiprocessingdef task1():    print("Process 1 is running")def task2():    print("Process 2 is running")if __name__ == "__main__":    p1 = multiprocessing.Process(target=task1)    p2 = multiprocessing.Process(target=task2)    p1.start()    p2.start()    p1.join()    p2.join()    print("All processes completed")
```

**Possible output:**

```
Process 1 is running
Process 2 is running
All processes completed
```

The first two messages can appear in either order.

**Why use&#x20;**`if __name__ == "__main__"`**?**

It prevents child processes from repeatedly starting the same process-creation code, especially on Windows.

# **5. Multithreading vs Multiprocessing**

| Multithreading       | Multiprocessing            |
| -------------------- | -------------------------- |
| Multiple threads     | Multiple processes         |
| Share process memory | Separate process memory    |
| Lightweight          | More resource usage        |
| Good for I/O tasks   | Useful for CPU-heavy tasks |

# **6. When should we use them?**

- **Multithreading:** Downloading files, network requests, waiting for API responses.
- **Multiprocessing:** Image processing, large calculations, CPU-intensive work.

# **7. Practice Task**

Create two functions:

```
def add_numbers():    print(10 + 20)def multiply_numbers():    print(10 * 20)
```

Your task:

1. Import `multiprocessing`.
2. Create two processes.
3. Start both processes.
4. Use `join()` to wait for completion.

Remember to use the `if __name__ == "__main__":` guard.

# **8. Interview Question**

**Q: What is the main difference between Multithreading and Multiprocessing?**

Answer: Multithreading runs multiple threads within one process, sharing its memory. Multiprocessing runs separate processes, each with its own memory space.

**Next topic:** Python `map()`, `filter()` and `reduce()` — useful functional programming concepts.



Great! 🚀 Today let's learn three useful Python functions:

# **Python&#x20;**`map()`**,&#x20;**`filter()`**&#x20;and&#x20;**`reduce()`

These functions help us process collections such as lists and tuples.

## **1.&#x20;**`map()`**&#x20;function**

**Meaning:** Applies a function to every item in a collection.

**Tamil:** List-ல் உள்ள ஒவ்வொரு value-க்கும் ஒரு operation செய்ய உதவும்.

Example: Multiply every number by 2.

```
numbers = [1, 2, 3, 4, 5]def double(n):    return n * 2result = map(double, numbers)print(list(result))
```

**Output:**

```
[2, 4, 6, 8, 10]
```

Explanation:

- `double()` – multiplies a number by 2.
- `map()` – applies `double()` to every number.
- `list()` – converts the map result into a list.

## **2.&#x20;**`filter()`**&#x20;function**

**Meaning:** Selects items that satisfy a condition.

**Tamil:** ஒரு condition-க்கு பொருந்தும் values மட்டும் எடுக்க உதவும்.

Example: Get even numbers.

```
numbers = [1, 2, 3, 4, 5, 6]def is_even(n):    return n % 2 == 0result = filter(is_even, numbers)print(list(result))
```

**Output:**

```
[2, 4, 6]
```

Explanation:

- `n % 2 == 0` checks whether a number is even.
- `filter()` keeps only values for which the function returns `True`.

## **3.&#x20;**`reduce()`**&#x20;function**

**Meaning:** Combines all values into one final result.

**Tamil:** பல values-ஐ ஒன்றாக combine செய்து ஒரு final result கொடுக்கும்.

`reduce()` is available in the `functools` module.

Example: Find the sum of all numbers.

```
from functools import reducenumbers = [1, 2, 3, 4, 5]def add(a, b):    return a + bresult = reduce(add, numbers)print(result)
```

**Output:**

```
15
```

How does it work?

```
1 + 2 = 3
3 + 3 = 6
6 + 4 = 10
10 + 5 = 15
```

## **4. Difference between them**

| Function   | Purpose          | Example        |
| ---------- | ---------------- | -------------- |
| `map()`    | Transform values | Double numbers |
| `filter()` | Select values    | Even numbers   |
| `reduce()` | Combine values   | Sum of numbers |

## **5. Real-world example**

Imagine a student marks list:

```
marks = [45, 80, 35, 90, 60]
```

- `map()` – add 5 marks to every value.
- `filter()` – select marks greater than or equal to 50.
- `reduce()` – calculate the total marks.

## **6. Practice Tasks**

Try these yourself:

1. Use `map()` to square numbers `[1, 2, 3, 4, 5]`.
2. Use `filter()` to find odd numbers `[1, 2, 3, 4, 5, 6]`.
3. Use `reduce()` to multiply all numbers `[1, 2, 3, 4]`.

## **7. Quick Quiz**

**Which function selects values based on a condition?**

`map()`

`filter()`

`reduce()`

Check answer

**Correct! 🎉&#x20;**`filter()`**&#x20;selects matching values.**

**Next topic:** Python Lambda Functions — writing small anonymous functions.
