# 🟢 MODULE 3: DATA STRUCTURES (Week 5-6)

> **"Bad programmers worry about the code. Good programmers worry about data structures and their relationships."** — Linus Torvalds

By the end of this module, you will understand how to store, organize, and manipulate collections of data in Python, analyze their performance, and build a CLI To-Do List application.

### 📚 Module Overview
- 3.1 Lists: Creation, Indexing, Slicing, and Basic Methods
- 3.2 List Operations: append, insert, remove, pop, sort, reverse
- 3.3 Identity vs. Equality (`is` vs `==`)
- 3.4 Tuples: Immutability, Packing & Unpacking
- 3.5 Dictionaries: Keys, Values, Methods, and Nested Dicts
- 3.6 Sets: Union, Intersection, Difference, and Membership
- 3.7 Advanced List & Dictionary Comprehensions
- 3.8 Stacks & Queues (using lists & collections.deque)
- 3.9 When to Use What? (Data Structure Selection Guide)
- **Mini Project:** CLI To-Do List Manager

---

## 📘 LESSON 3.1: Lists: Creation, Indexing, Slicing, & Methods

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_lists.asp
- Python.org Docs: https://docs.python.org/3/tutorial/introduction.html#lists
- CS50P: Week 2
- YouTube: "Python Lists, Tuples, and Sets" by Corey Schafer

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
A **list** is an ordered, mutable (changeable) collection of items. In Python, lists can hold items of different data types, though they typically hold items of the same type.

**Real-world analogy:** Think of a list as a row of lockers in a school. Each locker has an index (starting at 0), and you can open any locker to inspect, place, or change what's inside.

```
Index:      0       1       2        3       4
List:   ["Apple", "Web", "SQL", "Docker", "Git"]
Index:     -5      -4      -3       -2      -1
```

### 🔧 Syntax:
```python
# Creating an empty list
empty_list = []

# Creating a list with elements
fruits = ["apple", "banana", "cherry"]
```

### 📝 Basic Examples:

#### Example 1: Indexing (Accessing Items)
```python
fruits = ["apple", "banana", "cherry", "date"]
print(fruits[0])   # First element (index 0)
print(fruits[-1])  # Last element (negative indexing)
```
**Output:**
```
apple
date
```

#### Example 2: List Slicing
Slicing lets you extract a sublist. Syntax: `list[start:stop:step]` (stop index is exclusive).
```python
numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])  # Indices 1, 2, 3 -> [20, 30, 40]
print(numbers[:3])   # Start to index 2 -> [10, 20, 30]
print(numbers[2:])   # Index 2 to end -> [30, 40, 50]
print(numbers[::2])  # Every second element -> [10, 30, 50]
```
**Output:**
```
[20, 30, 40]
[10, 20, 30]
[30, 40, 50]
[10, 30, 50]
```

### 🚀 Advanced Slicing: Reversing
```python
# Slicing with negative step to reverse a list
names = ["Alice", "Bob", "Charlie"]
reversed_names = names[::-1]
print(reversed_names)
```
**Output:**
```
['Charlie', 'Bob', 'Alice']
```

### ⚠️ Common Mistakes:
#### ❌ Index Out of Range
```python
nums = [1, 2, 3]
print(nums[3])  # ❌ IndexError: list index out of range
```
**✅ Correct way:** Always verify the length of the list first using `len(nums)`.
```python
if len(nums) > 3:
    print(nums[3])
```

---

## 📘 LESSON 3.2: List Operations: append, insert, remove, pop, sort, reverse

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
Lists are **mutable**, meaning we can modify them after they are created. Python provides several built-in methods to add, remove, and arrange elements.

### 🔧 Method Guide:
* `append(x)`: Adds `x` to the end of the list.
* `insert(i, x)`: Inserts `x` at index `i`, shifting elements to the right.
* `remove(x)`: Searches and deletes the first occurrence of value `x`.
* `pop(i)`: Removes and returns the item at index `i` (defaults to the last element if no index is passed).
* `sort()`: Sorts the list in-place (alphabetical or numerical).
* `reverse()`: Reverses the elements of the list in-place.

### 📝 Basic Examples:

```python
languages = ["Python", "Java"]

# Add elements
languages.append("Go")          # ['Python', 'Java', 'Go']
languages.insert(1, "Swift")    # ['Python', 'Swift', 'Java', 'Go']
print("After adding:", languages)

# Remove elements
languages.remove("Java")        # Removes 'Java'
popped_lang = languages.pop(1)  # Removes and returns 'Swift'
print("After removing:", languages)
print("Popped item:", popped_lang)
```
**Output:**
```
After adding: ['Python', 'Swift', 'Java', 'Go']
After removing: ['Python', 'Go']
Popped item: Swift
```

### ⚠️ Common Mistakes:
#### ❌ `sort()` returns `None`
```python
nums = [3, 1, 2]
sorted_nums = nums.sort()  # ❌ sorted_nums is now None!
```
**Why it's wrong:** The `sort()` method sorts the list *in-place* and returns `None`. It does not return the new sorted list.
**✅ Correct way:**
```python
nums = [3, 1, 2]
nums.sort()  # ✅ nums is now [1, 2, 3]
# or use the built-in sorted() function which returns a new list:
sorted_nums = sorted(nums)
```

---

## 📘 LESSON 3.3: Identity vs. Equality (`is` vs `==`)

### 📚 References:
- Real Python: "Python 'is' vs '==' Comparison Operators"

### 🎯 Difficulty Level: Beginner / Intermediate

### 💡 Explanation:
In Python, there is a major difference between checking if two variables have the **same value** and checking if they point to the **same object in memory**.

* `==` checks for **Equality**: Do the two variables contain the same values?
* `is` checks for **Identity**: Do the two variables point to the exact same object/address in memory?

**Real-world analogy:** Imagine two identical keys. They look identical, have the same cuts, and unlock the same door (`==`). But they are still two separate metal objects (`is` is False). If you have one key and copy a reference to it, you now have two references pointing to the exact same physical key (`is` is True).

```
a = [1, 2]  ----->  Object [1, 2] at Memory Address 10492
b = [1, 2]  ----->  Object [1, 2] at Memory Address 10580 (Different object!)
c = a       ----->  Points directly to Memory Address 10492 (Same object!)
```

### 📝 Basic Examples:

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a  # c points to the exact same list a in memory

print(a == b)  # True  (they have the same contents)
print(a is b)  # False (they are separate lists in memory)
print(a is c)  # True  (c is just another name for a)

# Modifying 'a' will also change 'c'!
a.append(4)
print(c)  # Output: [1, 2, 3, 4]
```

---

## 📘 LESSON 3.4: Tuples: Immutability, Packing & Unpacking

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_tuples.asp

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
A **tuple** is an ordered collection of items that is **immutable** (cannot be changed after creation). You cannot add, remove, or modify elements once the tuple exists.

**Why use tuples instead of lists?**
1. **Safety:** Protects data that should never change (like GPS coordinates: latitude, longitude).
2. **Speed:** Tuples are slightly faster and take up less memory than lists.
3. **Dictionary Keys:** Because tuples are immutable, they can be used as keys in dictionaries (lists cannot).

### 🔧 Syntax:
```python
# Defining a tuple
coordinates = (40.7128, -74.0060)

# Single item tuple must have a trailing comma!
single_item = (5,)  # Without the comma, Python treats it as a standard number in parentheses.
```

### 📝 Basic Examples:

#### Example 1: Tuple Unpacking
```python
point = (4, 5, 6)
x, y, z = point  # Extracts elements into separate variables
print(f"x: {x}, y: {y}, z: {z}")
```
**Output:**
```
x: 4, y: 5, z: 6
```

#### Example 2: Swapping variables using tuples
```python
a = 10
b = 20
a, b = b, a  # Python packs (b, a) as a tuple and unpacks it back to a, b
print(f"a: {a}, b: {b}")
```
**Output:**
```
a: 20, b: 10
```

---

## 📘 LESSON 3.5: Dictionaries: Keys, Values, Methods, & Nested Dicts

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_dictionaries.asp
- YouTube: "Python Dictionaries" by Corey Schafer

### 🎯 Difficulty Level: Beginner / Intermediate

### 💡 Explanation:
A **dictionary** is an unordered, mutable collection of **key-value pairs**. It works like a physical dictionary: you look up a word (the key) to get its definition (the value).
- Keys must be unique and immutable (strings, integers, tuples).
- Lookups in a dictionary are extremely fast (constant time, O(1)).

### 📝 Basic Examples:

#### Example 1: Key Lookup and Insertion
```python
student = {
    "name": "Alice",
    "grade": "A",
    "passed": True
}

# Accessing values
print(student["name"])

# Safe lookup using get() - avoids KeyError if key is missing!
print(student.get("age", "Not Provided"))

# Modifying and adding
student["grade"] = "A+"
student["email"] = "alice@school.edu"
print(student)
```
**Output:**
```
Alice
Not Provided
{'name': 'Alice', 'grade': 'A+', 'passed': True, 'email': 'alice@school.edu'}
```

#### Example 2: Iterating over a dictionary
```python
inventory = {"apples": 10, "bananas": 5}

for item, count in inventory.items():
    print(f"We have {count} {item}")
```
**Output:**
```
We have 10 apples
We have 5 bananas
```

---

## 📘 LESSON 3.6: Sets: Union, Intersection, Difference

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_sets.asp

### 🎯 Difficulty Level: Beginner / Intermediate

### 💡 Explanation:
A **set** is an unordered collection of **unique** items. Sets do not allow duplicates. They are highly optimized for check-membership tests (`x in set`).

### 📝 Basic Examples:

#### Example 1: Set Operations
```python
admins = {"Alice", "Bob"}
moderators = {"Bob", "Charlie"}

# Union (all unique users)
print("All staff:", admins.union(moderators))

# Intersection (users in both sets)
print("Both admin and mod:", admins.intersection(moderators))

# Difference (admins who are not moderators)
print("Only admins:", admins.difference(moderators))
```
**Output:**
```
All staff: {'Alice', 'Charlie', 'Bob'}
Both admin and mod: {'Bob'}
Only admins: {'Alice'}
```

#### Example 2: Removing Duplicates from a List
```python
emails = ["a@test.com", "b@test.com", "a@test.com"]
unique_emails = list(set(emails))
print(unique_emails)
```
**Output:**
```
['a@test.com', 'b@test.com']
```

---

## 📘 LESSON 3.7: Advanced List & Dictionary Comprehensions

### 🎯 Difficulty Level: Intermediate

### 💡 Explanation:
Now that we understand multiple data structures, we can use comprehensions to write elegant, fast transformations.

### 📝 Examples:

#### Example 1: Flattening a 2D matrix (Nested loop comprehension)
```python
matrix = [[1, 2], [3, 4], [5, 6]]
flat_list = [num for row in matrix for num in row]
print(flat_list)
```
**Output:**
```
[1, 2, 3, 4, 5, 6]
```

#### Example 2: Dictionary Comprehension
```python
words = ["apple", "bat", "carrot"]
# Create word length dictionary
word_lengths = {w: len(w) for w in words}
print(word_lengths)
```
**Output:**
```
{'apple': 5, 'bat': 3, 'carrot': 6}
```

---

## 📘 LESSON 3.8: Stacks & Queues

### 🎯 Difficulty Level: Intermediate / Advanced

### 💡 Explanation:
* **Stack (LIFO - Last In, First Out):** The last element added is the first one removed. Think of a stack of plates: you place plates on top and take plates off from the top. We implement stacks using a standard list with `.append()` and `.pop()`.
* **Queue (FIFO - First In, First Out):** The first element added is the first one removed. Think of a line of people waiting for tickets. We implement queues using `collections.deque` because popping from the front of a standard list is slow (takes O(N) time).

```
Stack (LIFO):             Queue (FIFO):
  [ Plate C ] <- Top        [ Person A ] -> [ Person B ] -> [ Person C ]
  [ Plate B ]               (Exits Front)                   (Enters Back)
  [ Plate A ]
```

### 📝 Examples:

#### Example 1: Implementing a Stack (List)
```python
history = []
# Visit pages
history.append("google.com")
history.append("python.org")
history.append("github.com")

# Press Back Button
print("Back from:", history.pop())
print("Current page:", history[-1])
```
**Output:**
```
Back from: github.com
Current page: python.org
```

#### Example 2: Implementing a Queue (`deque`)
```python
from collections import deque

ticket_line = deque()
# People join the line
ticket_line.append("Alice")
ticket_line.append("Bob")

# Serve people in order
print("Served:", ticket_line.popleft())
print("Next in line:", ticket_line[0])
```
**Output:**
```
Served: Alice
Next in line: Bob
```

---

## 📘 LESSON 3.9: When to Use What?

### 🎯 Data Structure Performance Guide:

| Structure | Ordered? | Mutable? | Allows Duplicates? | Value Lookup | Membership Check (`in`) | Primary Use Case |
|-----------|----------|----------|--------------------|--------------|-------------------------|------------------|
| **List** | Yes | Yes | Yes | O(1) by index | O(N) (Slow) | General ordered sequential data |
| **Tuple** | Yes | No | Yes | O(1) by index | O(N) (Slow) | Fixed records (coordinates, constant values) |
| **Dict** | Yes (3.7+) | Yes | Keys (No) | O(1) by key (Fast) | O(1) for keys (Fast) | High-speed key-value lookups |
| **Set** | No | Yes | No | N/A | O(1) (Fast) | Unique collections, membership tests |

---

## 🧪 Practice Problems & Solutions

### Problem 1 (Easy): Unique Word Counter
Given a string of words, count how many unique words there are (case-insensitive).
- *Input:* `"Python is fun and python is powerful"`
- *Output:* `5` (python, is, fun, and, powerful)

### Problem 2 (Medium): Merge Inventories
Write a function that merges two dictionaries containing shop inventory items and quantities. If a key is present in both dictionaries, sum their values.
- *Input:* `d1 = {"apples": 10, "bananas": 5}`, `d2 = {"apples": 8, "oranges": 15}`
- *Output:* `{"apples": 18, "bananas": 5, "oranges": 15}`

### Problem 3 (Hard): Find All Duplicates in O(N)
Write a function that takes a list of integers and returns all elements that appear more than once. The solution must run in O(N) time complexity.
- *Input:* `[4, 3, 2, 7, 8, 2, 3, 1]`
- *Output:* `[2, 3]`

---

## ✅ Solutions

### Solution 1:
```python
def count_unique_words(text):
    words = text.lower().split()
    unique_words = set(words)
    return len(unique_words)

# Verification
text = "Python is fun and python is powerful"
print(count_unique_words(text))  # 5
```
**Explanation:** We convert the string to lowercase to make it case-insensitive, split the text into a list of words, convert it into a set to automatically drop all duplicate words, and return the length of the set.
* **Time Complexity:** O(N) where N is the length of the text.
* **Space Complexity:** O(W) where W is the number of unique words.

### Solution 2:
```python
def merge_inventories(inv1, inv2):
    merged = inv1.copy()  # Create a copy so we don't modify the input
    for item, qty in inv2.items():
        # Get current quantity in merged inventory, default to 0 if not present
        merged[item] = merged.get(item, 0) + qty
    return merged

d1 = {"apples": 10, "bananas": 5}
d2 = {"apples": 8, "oranges": 15}
print(merge_inventories(d1, d2))
```
**Explanation:** We duplicate the first dictionary. We iterate over the items in the second dictionary. By using the safe `.get(item, 0)` lookup, we fetch either the existing quantity in the copy or `0` if it's not present, add the new quantity, and save it.
* **Time Complexity:** O(N + M) where N and M are the sizes of the dictionaries.
* **Space Complexity:** O(N + M) for the new merged dictionary.

### Solution 3:
```python
def find_duplicates(nums):
    seen = set()
    duplicates = set()
    for num in nums:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    return list(duplicates)

print(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]))  # [2, 3]
```
**Explanation:** Checking if an element exists in a `list` is slow (O(N)), but checking in a `set` is extremely fast (O(1)). We iterate through the numbers once. If we have seen a number before, we add it to a `duplicates` set. Otherwise, we add it to the `seen` set.
* **Time Complexity:** O(N) since we perform N loop iterations and set operations take O(1) time.
* **Space Complexity:** O(N) to store elements in sets.

---

## 🎯 LeetCode Challenge: Two Sum (LeetCode #1)

Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.

### Brute Force (O(N^2) time):
Check all pairs of numbers in the list using nested loops. Slow for large lists.

### Optimized Approach (O(N) time using Dictionaries):
We can use a dictionary to save numbers and their indices. For each number, calculate the complement needed to reach target (`complement = target - current_number`). Check if complement is in the dictionary. If it is, we found the pair!

### Solution Code:
```python
def two_sum(nums, target):
    seen_map = {}  # Stores value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen_map:
            # Found pair! Return indices
            return [seen_map[complement], i]
        # Save current number and index to map
        seen_map[num] = i
    return []

# Verification
print(two_sum([2, 7, 11, 15], 9))  # Output: [0, 1] (since 2 + 7 = 9)
```

---

## 🛠️ Mini Project: CLI To-Do List Manager

Build a command-line program that allows users to manage a to-do list, which automatically saves/loads tasks from a JSON file.

### Requirements:
- Users can add tasks.
- Users can view tasks along with completion status.
- Users can mark a task as completed.
- Tasks are saved to `todo.json` on exit and loaded automatically on startup.

### Solution Code:
```python
import json
import os

TODO_FILE = "todo.json"

def load_tasks():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TODO_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def main():
    tasks = load_tasks()
    
    while True:
        print("\n--- 📝 TO-DO LIST MANAGER ---")
        if not tasks:
            print("(No tasks yet!)")
        else:
            for i, task in enumerate(tasks, 1):
                status = "✅" if task["completed"] else "❌"
                print(f"{i}. [{status}] {task['title']}")
        
        print("\nOptions: 1. Add Task | 2. Complete Task | 3. Save & Exit")
        choice = input("Enter choice (1-3): ").strip()
        
        if choice == "1":
            title = input("Enter task title: ").strip()
            if title:
                tasks.append({"title": title, "completed": False})
                print("Task added!")
        elif choice == "2":
            try:
                task_num = int(input("Enter task number to complete: "))
                idx = task_num - 1
                if 0 <= idx < len(tasks):
                    tasks[idx]["completed"] = True
                    print("Task completed!")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "3":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    # Remove # to run locally:
    # main()
    pass
```

---

## 📊 MODULE 3 PROGRESS CHECK

### ✅ Self-Assessment Quiz
1. Which operator compares values for equality? (`==`)
2. What is the average time complexity of looking up a value in a dictionary? (O(1))
3. Why is `deque` preferred over `list` for implementing queues? (Popping elements from front of a list takes O(N) time; deque takes O(1) time)
4. Are Python tuples mutable or immutable? (Immutable)

---

## 🎉 MODULE 3 COMPLETE!
### 📈 Progress: Module 3 of 10 complete (30%)
### ⏭️ Next Steps:
**→ Continue to [Module 4: Functions](./module-04-functions.md)** where we will learn to build reusable blocks of code, understand arguments, return types, scope, and decorators!
