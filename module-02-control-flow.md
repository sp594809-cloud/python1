# 🟢 MODULE 2: CONTROL FLOW (Week 3-4)

> **"First, solve the problem. Then, write the code."** — John Johnson

In this module, you will learn how to make your programs dynamic and interactive. Instead of executing code straight from top-to-bottom, you will learn how to make decisions using conditional statements and repeat actions using loops.

### 📚 Module Overview
- 2.1 If/Elif/Else Statements
- 2.2 Nested Conditions
- 2.3 Match-Case (Python 3.10+)
- 2.4 For Loops and range()
- 2.5 While Loops
- 2.6 Loop Control: Break, Continue, and Pass
- 2.7 Nested Loops
- 2.8 List Comprehensions (Basic Introduction)
- **Mini Project:** Number Guessing Game & Quiz Game

---

## 📘 LESSON 2.1: If/Elif/Else Statements

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_conditions.asp
- CS50P: Week 1
- YouTube: "Python If/Else" by Corey Schafer

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
By default, Python runs code line-by-line. A **conditional statement** lets your code make decisions and skip blocks depending on whether a condition is true or false.

**Real-world analogy:** Think of a fork in the road:
- **If** it's raining, you take an umbrella.
- **Else if (elif)** it's freezing, you wear a heavy coat.
- **Else** (otherwise), you wear normal clothes.

### 🔧 Syntax:
```python
if condition1:
    # Runs if condition1 is True
elif condition2:
    # Runs if condition1 is False and condition2 is True
else:
    # Runs if none of the above are True
```
*🚨 **CRITICAL RULE:** Python uses **indentation** (usually 4 spaces) to define which code belongs inside each block. Incorrect indentation will cause errors!*

### 📝 Basic Examples:

#### Example 1: Simple If-Else
```python
age = 18
if age >= 18:
    print("You can vote!")
else:
    print("Sorry, you must be 18 or older.")
```
**Output:**
```
You can vote!
```

#### Example 2: Multiple Choices (If-Elif-Else)
```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Your grade is: {grade}")
```
**Output:**
```
Your grade is: B
```

### ⚠️ Common Mistakes:

#### ❌ Mistake 1: Forgetting the colon `:`
```python
if age >= 18  # ❌ SyntaxError: expected ':'
    print("Adult")
```
**✅ Correct:** Always end condition statements with a colon.
```python
if age >= 18:
    print("Adult")
```

#### ❌ Mistake 2: Indentation mismatch
```python
if age >= 18:
print("Adult")  # ❌ IndentationError: expected an indented block
```
**✅ Correct:** Indent the inner block by 4 spaces.
```python
if age >= 18:
    print("Adult")
```

### 🧪 Practice Problems:
1. **Pass/Fail:** Write a program that asks a user for their score out of 100. If the score is 50 or above, print "Passed", otherwise print "Failed".

---

## 📘 LESSON 2.2: Nested Conditions

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
You can put conditional statements inside other conditional statements to make more complex decisions.

### 📝 Basic Examples:

#### Example 1: Nested Ifs
```python
is_weekend = True
is_sunny = False

if is_weekend:
    if is_sunny:
        print("Let's go to the beach!")
    else:
        print("It's the weekend, but we should stay indoors.")
else:
    print("It's a weekday, time for work/study.")
```
**Output:**
```
It's the weekend, but we should stay indoors.
```

### ⚠️ Common Mistakes:
Too many nested levels make code very hard to read (sometimes called the "Pyramid of Doom").
**✅ Better Alternative:** Use logical operators (`and` / `or`) to combine conditions.
```python
if is_weekend and is_sunny:
    print("Beach time!")
```

---

## 📘 LESSON 2.3: Match-Case (Python 3.10+)

### 📚 References:
- Real Python: "How to Use Match-Case in Python"

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
Introduced in Python 3.10, the `match` statement is a cleaner alternative to writing many `if-elif-else` conditions when comparing a single variable against specific constant values. It matches structural patterns.

### 🔧 Syntax:
```python
match variable:
    case value1:
        # runs if variable == value1
    case value2:
        # runs if variable == value2
    case _:
        # wildcard (default case - runs if no match is found)
```

### 📝 Basic Examples:

```python
day = "Saturday"

match day:
    case "Monday" | "Friday":
        print("Weekday")
    case "Saturday" | "Sunday":
        print("Weekend!")
    case _:
        print("Midweek day")
```
**Output:**
```
Weekend!
```

---

## 📘 LESSON 2.4: For Loops and range()

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_for_loops.asp
- YouTube: "Python Loops" by Corey Schafer

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
A **for loop** is used to iterate over a sequence (such as a string, range of numbers, or list) and execute a block of code for each item in that sequence.

### 🔧 Syntax:
```python
for item in sequence:
    # Code to repeat
```

### 📝 Basic Examples:

#### Example 1: Iterating over a String
```python
word = "Code"
for char in word:
    print(char)
```
**Output:**
```
C
o
d
e
```

#### Example 2: Using the `range()` function
The `range(start, stop, step)` function generates a sequence of numbers. 
*Note: `stop` is exclusive.*
```python
# Prints 0 to 4
for i in range(5):
    print(i, end=" ")
print()

# Prints 1 to 5
for i in range(1, 6):
    print(i, end=" ")
print()

# Count down: Prints 5 down to 1
for i in range(5, 0, -1):
    print(i, end=" ")
```
**Output:**
```
0 1 2 3 4 
1 2 3 4 5 
5 4 3 2 1
```

### ⚠️ Common Mistakes:

#### ❌ Mistake 1: Forgetting range() is exclusive of the end value
```python
# Intending to print 1 to 10
for i in range(1, 10):
    print(i)  # ❌ Only prints 1 to 9!
```
**✅ Correct:**
```python
for i in range(1, 11):
    print(i)
```

### 🧪 Practice Problems:
1. **Sum of Numbers:** Write a program that calculates and prints the sum of all numbers from 1 to 100 using a `for` loop.

---

## 📘 LESSON 2.5: While Loops

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_while_loops.asp
- Real Python: "Python while Loops"

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
A **while loop** repeats a block of code **as long as** a specified condition remains `True`. You use a while loop when you do not know beforehand how many times you need to loop.

**Real-world analogy:** Pouring water into a glass. You keep pouring **while** the glass is not full.

### 🔧 Syntax:
```python
while condition:
    # Code to repeat
    # Update state (so condition eventually becomes False)
```

### 📝 Basic Examples:

#### Example 1: Basic Counter
```python
count = 1
while count <= 3:
    print(count)
    count += 1  # Increment to prevent infinite loop
```
**Output:**
```
1
2
3
```

#### Example 2: Input Sentinel Loop
```python
user_input = ""
while user_input.lower() != "quit":
    user_input = input("Type something (or 'quit' to exit): ")
    print(f"You typed: {user_input}")
```

### ⚠️ Common Mistakes:

#### ❌ Mistake 1: Infinite Loop (Forgot to update condition variable)
```python
count = 1
while count <= 3:
    print(count)
    # ❌ Forgot to do count += 1. Runs FOREVER!
```
**✅ Correct:** Ensure the condition changes inside the loop so that the loop can terminate.

---

## 📘 LESSON 2.6: Loop Control: Break, Continue, and Pass

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_break.asp

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
These keywords alter the default execution flow of loops:
- `break`: Stops the loop completely and jumps outside it.
- `continue`: Skips the rest of the current iteration and jumps directly to the next loop pass.
- `pass`: A placeholder statement that does absolutely nothing.

### 📝 Basic Examples:

#### Example 1: Exiting early with `break`
```python
for number in range(1, 10):
    if number == 5:
        break  # Exit loop immediately
    print(number, end=" ")
```
**Output:**
```
1 2 3 4
```

#### Example 2: Skipping iterations with `continue`
```python
for number in range(1, 6):
    if number == 3:
        continue  # Skip printing 3
    print(number, end=" ")
```
**Output:**
```
1 2 4 5
```

---

## 📘 LESSON 2.7: Nested Loops

### 🎯 Difficulty Level: Beginner / Intermediate

### 💡 Explanation:
A nested loop is a loop inside another loop. The inner loop completes all of its iterations for every single iteration of the outer loop.

### 📝 Basic Examples:

#### Example 1: Printing a Grid
```python
for row in range(2):
    for col in range(3):
        print(f"[{row},{col}]", end=" ")
    print()  # Print newline after each row
```
**Output:**
```
[0,0] [0,1] [0,2] 
[1,0] [1,1] [1,2] 
```

### 🧪 Practice Problems:
1. **Multiplication Table:** Write a nested loop that prints a simple multiplication table for numbers 1 to 5.

---

## 📘 LESSON 2.8: List Comprehensions (Basic Introduction)

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_lists_comprehension.asp
- Real Python: "List Comprehension in Python"

### 🎯 Difficulty Level: Beginner / Intermediate

### 💡 Explanation:
List comprehension offers a shorter, cleaner syntax to create a new list from an existing sequence. It is essentially a for loop written in a single line inside square brackets.

### 🔧 Syntax Comparison:

**Traditional Way:**
```python
squares = []
for x in range(5):
    squares.append(x * x)
```

**List Comprehension Way:**
```python
squares = [x * x for x in range(5)]
```

### 📝 Basic Examples:

#### Example 1: Transforming values
```python
nums = [1, 2, 3, 4]
doubled = [n * 2 for n in nums]
print(doubled)
```
**Output:**
```
[2, 4, 6, 8]
```

#### Example 2: Simple filtering (with if condition)
```python
nums = range(10)
evens = [x for x in nums if x % 2 == 0]
print(evens)
```
**Output:**
```
[0, 2, 4, 6, 8]
```

### ⚠️ Common Mistakes:
Overusing comprehensions for highly complex logic makes the code difficult to read.
**✅ Pro Tip:** If your list comprehension takes more than one line or has multiple complex checks, write it as a standard for loop instead.

### 🧪 Practice Problems:
1. **Lengths list:** Write a list comprehension that takes a list of names `["Alice", "Bob", "Charlie"]` and produces a list containing the lengths of each name: `[5, 3, 7]`.
2. **Positive filter:** Write a list comprehension that filters out negative numbers from `[10, -5, 20, -1, 0, 8]` to produce only non-negative numbers: `[10, 20, 0, 8]`.

---

## 🛠️ MODULE 2 MINI PROJECTS

### Project A: Number Guessing Game
Create a simple guessing game where the computer selects a secret number, and the user must guess it.

#### Requirements:
- The computer picks a random number from 1 to 20.
- The user gets up to 5 attempts to guess.
- After each incorrect guess, print whether the guess was "Too High" or "Too Low".
- Stop looping if the user guesses correctly or runs out of attempts.

#### Solution Code:
```python
import random

# Generate a random integer from 1 to 20
secret_number = random.randint(1, 20)
max_attempts = 5
attempts = 0

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 20.")

while attempts < max_attempts:
    guess = int(input(f"Attempt {attempts + 1}/{max_attempts}. Take a guess: "))
    attempts += 1
    
    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print(f"Awesome! You guessed it in {attempts} attempts!")
        break
else:
    print(f"Game over! The correct number was {secret_number}.")
```

---

## 📊 MODULE 2 PROGRESS CHECK

### ✅ Self-Assessment Quiz
1. Which loop structure is preferred when you know the exact number of iterations? (`for` loop)
2. What does the `continue` statement do? (Skips the rest of current loop iteration and goes to the next check)
3. Write the output of `[x for x in range(3)]`. (`[0, 1, 2]`)
4. How do you declare a default match case in Python's Match statement? (Using `case _:`)

---

## 🎉 MODULE 2 COMPLETE!
### 📈 Progress: Module 2 of 10 complete (20%)
### ⏭️ Next Steps:
**→ Continue to [Module 3: Data Structures](./module-03-data-structures.md)** where we will dive into complex collections (Lists, Tuples, Dictionaries, Sets) and examine their search and access times!
