# 🟢 MODULE 1: PYTHON BASICS (Week 1-2)

> **"The journey of a thousand miles begins with a single line of code."** — Adapted from Lao Tzu

Welcome to Module 1! In this module, you will learn the fundamentals of Python, set up your workspace, understand how Python stores and manipulates data, and build your very first interactive program: a Personal Info Card Generator.

### 📚 Module Overview
- 1.1 What is Python? Installation & Setup
- 1.2 Variables, Naming Rules, and Basic Assignment
- 1.3 Core Data Types: int, float, str, bool, None
- 1.4 Operators: Arithmetic, Comparison, Logical, and Assignment
- 1.5 Strings: Indexing, Slicing, Methods, and f-strings
- 1.6 Input/Output: print(), input(), and basic formatting
- 1.7 Type Conversion: Implicit and Explicit
- 1.8 Comments and Docstrings
- **Mini Project:** Personal Info Card Generator

---

## 📘 LESSON 1.1: What is Python? Installation & Setup

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_intro.asp
- Python.org: https://www.python.org/about/gettingstarted/
- CS50P: Week 0
- YouTube: "Python Tutorial for Beginners" by Corey Schafer

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
Python is a **high-level**, **interpreted**, **general-purpose** programming language created by **Guido van Rossum** in 1991. 
- **High-level:** It reads almost like English. You don't have to manage computer hardware memory manually.
- **Interpreted:** Python runs your code line-by-line, from top to bottom.
- **General-purpose:** It can build websites, automate tasks, analyze data, and build AI models.

**Real-world analogy:** Think of Python as writing a recipe. The computer is the chef, and it follows your steps exactly, one by one.

### 🔧 Your First Program:

To print a message to the screen, we use the `print()` function:

```python
# This is a comment. Python ignores this line.
print("Hello, World!")
```

**Line-by-line explanation:**
- `# This is a comment...` — Any line starting with `#` is a comment. It is just for humans to read.
- `print(...)` — A built-in command that tells the computer to show text on the screen.
- `"Hello, World!"` — The text to print. In programming, text is called a **string** and must be enclosed in quotes (`"..."` or `'...'`).

**Output:**
```
Hello, World!
```

### 📝 Basic Examples:

#### Example 1: Printing multiple lines
```python
print("Welcome to Python!")
print("Let's learn step-by-step.")
```
**Output:**
```
Welcome to Python!
Let's learn step-by-step.
```

#### Example 2: Printing numbers and arithmetic
```python
print(42)
print(5 + 3)
```
**Output:**
```
42
8
```

### ⚠️ Common Mistakes:

#### ❌ Mistake 1: Missing Parentheses
```python
print "Hello"  # ❌ SyntaxError: Missing parentheses in call to 'print'
```
**✅ Correct:**
```python
print("Hello")
```

#### ❌ Mistake 2: Unmatched Quotes
```python
print("Hello')  # ❌ SyntaxError: EOL while scanning string literal
```
**✅ Correct:** Always match double quotes with double quotes, and single quotes with single quotes.
```python
print("Hello")
# or
print('Hello')
```

### 🧪 Practice Problems:
1. **Print Profile:** Write a program that prints your name and your favorite color on two separate lines.
2. **ASCII Face:** Print a simple smiley face using print statements: `:-)`
3. **Simple Math:** Print the result of `12 * 12` to the screen.

---

## 📘 LESSON 1.2: Variables, Naming Rules, and Basic Assignment

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_variables.asp
- YouTube: "Python Variables" by Bro Code

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
A **variable** is a named container that stores data. 

**Real-world analogy:** Think of a variable as a labeled storage box. 
1. You label a box `age`.
2. You place the number `25` inside it.
3. Whenever you tell Python to open the `age` box, it shows you `25`.

```
Variable Name (Label)  -->  age
                              |
                              v
Value (Inside Box)    -->   [ 25 ]
```

### 🔧 Syntax:
```python
variable_name = value
```
*Note: In Python, you do not need to specify what kind of data the box holds. Python figures it out automatically!*

### 📝 Basic Examples:

#### Example 1: Creating and using variables
```python
first_name = "Alice"
age = 25

print("Name:")
print(first_name)
print("Age:")
print(age)
```
**Output:**
```
Name:
Alice
Age:
25
```

#### Example 2: Reassigning a variable
```python
score = 10
print(score)

score = 20  # Overwrite the old value
print(score)
```
**Output:**
```
10
20
```

### 🏷️ Naming Rules:
To keep your code clean and prevent errors, follow these rules:
1. **Can only start with:** a letter or an underscore `_`. (Never start with a number!)
2. **Can only contain:** alphanumeric characters (`A-Z`, `a-z`, `0-9`) and underscores.
3. **Case-sensitive:** `age`, `Age`, and `AGE` are three different variables.
4. **Style Guide (PEP 8):** Use lowercase words separated by underscores (`snake_case`) for variable names (e.g., `user_age`, `total_price`).
5. **Reserved Words:** You cannot use words that Python already uses (like `print`, `if`, `while`, `True`).

### ⚠️ Common Mistakes:

#### ❌ Mistake 1: Starting with a number
```python
1st_place = "Gold"  # ❌ SyntaxError: invalid decimal literal
```
**✅ Correct:**
```python
first_place = "Gold"
```

#### ❌ Mistake 2: Using spaces in names
```python
user age = 30  # ❌ SyntaxError: invalid syntax
```
**✅ Correct:**
```python
user_age = 30
```

### 🧪 Practice Problems:
1. **Swap Values:** Create two variables: `x = 5` and `y = 10`. Swap their values so that `x` becomes `10` and `y` becomes `5`, then print them. (Try doing this with and without creating a third helper variable!)
2. **Invalid Names:** Look at these variable names: `my-name`, `my_name`, `class`, `_data`, `2users`. Identify which ones are invalid in Python.

---

## 📘 LESSON 1.3: Core Data Types: int, float, str, bool, None

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_datatypes.asp
- Real Python: "Basic Data Types in Python"

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
Different values have different types. You cannot do the same operations on text as you do on numbers. Python has five primary simple data types:

| Type Name | Code Name | Description | Example |
|-----------|-----------|-------------|---------|
| **Integer** | `int` | Whole numbers (positive, negative, or zero) | `42`, `-10` |
| **Floating Point** | `float` | Numbers with decimal points | `3.14`, `-0.001` |
| **String** | `str` | Text enclosed in quotes | `"Python"`, `'Hello'` |
| **Boolean** | `bool` | True or False states | `True`, `False` |
| **NoneType** | `None` | Represents the absence of a value | `None` |

### 📝 Basic Examples:

#### Example 1: Finding the type of a variable
We can check the type of any variable using the built-in `type()` function:
```python
age = 29
height = 5.9
name = "Charlie"
is_happy = True
secret_key = None

print(type(age))
print(type(height))
print(type(name))
print(type(is_happy))
print(type(secret_key))
```
**Output:**
```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'NoneType'>
```

### ⚠️ Common Mistakes:

#### ❌ Mistake 1: Confusing String vs. Numeric Types
```python
num1 = "5"
num2 = "10"
print(num1 + num2)  # ❌ Prints "510" instead of 15!
```
**Why it's wrong:** Because `"5"` and `"10"` are inside quotes, Python treats them as text (strings) and joins them together.
**✅ Correct:**
```python
num1 = 5
num2 = 10
print(num1 + num2)  # 15
```

#### ❌ Mistake 2: Case sensitivity in Booleans
```python
is_active = true  # ❌ NameError: name 'true' is not defined
```
**✅ Correct:** Always capitalize `True` and `False` in Python.
```python
is_active = True
```

### 🧪 Practice Problems:
1. Identify the data type of the following values:
   - `4.0`
   - `"False"`
   - `False`
   - `0`
   - `None`

---

## 📘 LESSON 1.4: Operators: Arithmetic, Comparison, Logical, and Assignment

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_operators.asp
- YouTube: "Python Operators" by Bro Code

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
Operators are symbols that perform calculations or comparisons on data values.

### 1. Arithmetic Operators (Math)
| Symbol | Operation | Description | Example | Result |
|--------|-----------|-------------|---------|--------|
| `+` | Addition | Adds two numbers | `5 + 3` | `8` |
| `-` | Subtraction | Subtracts one from another | `10 - 4` | `6` |
| `*` | Multiplication | Multiplies two numbers | `3 * 4` | `12` |
| `/` | True Division | Divides and returns a float | `7 / 2` | `3.5` |
| `//` | Floor Division | Divides and cuts off decimals | `7 // 2` | `3` |
| `%` | Modulo | Returns the remainder of division | `7 % 2` | `1` |
| `**` | Exponentiation | Raises to a power | `2 ** 3` | `8` |

### 2. Comparison Operators (Check Conditions)
These always return a Boolean: `True` or `False`.
* `==` Equal to (e.g., `5 == 5` is `True`)
* `!=` Not equal to (e.g., `5 != 3` is `True`)
* `>` Greater than
* `<` Less than
* `>=` Greater than or equal to
* `<=` Less than or equal to

### 3. Logical Operators (Combine Conditions)
* `and` : Returns `True` only if **both** sides are True (e.g., `True and False` is `False`).
* `or` : Returns `True` if **at least one** side is True (e.g., `True or False` is `True`).
* `not` : Reverses the Boolean state (e.g., `not True` is `False`).

### 4. Assignment Shortcuts
```python
x = 5
x += 3  # Shortcut for x = x + 3  -> x becomes 8
x *= 2  # Shortcut for x = x * 2  -> x becomes 16
```

### 📝 Basic Examples:

#### Example 1: Basic Math
```python
print(15 % 4)   # 3 (since 4 goes into 15 three times, with a remainder of 3)
print(2 ** 4)   # 16 (2 * 2 * 2 * 2)
```

#### Example 2: Combined Logical Operations
```python
age = 20
has_ticket = True
print(age >= 18 and has_ticket)  # True
```

### ⚠️ Common Mistakes:

#### ❌ Mistake 1: Using `=` instead of `==` to compare
```python
x = 5
print(x = 5)  # ❌ TypeError: invalid keyword argument
```
**Why it's wrong:** `=` is for *assigning* values to variables. `==` is for *comparing* values.
**✅ Correct:**
```python
x = 5
print(x == 5)  # True
```

### 🧪 Practice Problems:
1. **Odd Check:** Write a program that prints `True` if a variable `number` is odd, and `False` if it is even. (Hint: Use `%`).
2. **Boolean Logic:** Given `a = True`, `b = False`, `c = True`. Work out the value of `(a or b) and not c`.

---

## 📘 LESSON 1.5: Strings: Indexing, Slicing, Methods, and f-strings

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_strings.asp
- Real Python: "Strings and Character Data in Python"

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
A string is a sequence of characters. Python indexes characters starting from `0`.

```
Character:   P   y   t   h   o   n
Index:       0   1   2   3   4   5
Neg Index:  -6  -5  -4  -3  -2  -1
```

### 🔧 Slicing Syntax:
```python
string[start:stop:step]
# start: index of first character you want (inclusive)
# stop: index where you want to end (exclusive - doesn't include this character!)
# step: index stride (default is 1)
```

### 📝 Basic Examples:

#### Example 1: Indexing and Slicing
```python
word = "Python"
print(word[0])    # 'P'
print(word[-1])   # 'n'
print(word[0:3])  # 'Pyt' (indices 0, 1, 2)
print(word[2:])   # 'thon' (index 2 to the end)
```

#### Example 2: f-strings (String Formatting)
To put variables inside a string easily, prefix the string with an `f` and place variable names in curly braces `{}`.
```python
name = "Alice"
age = 25
message = f"Hello, my name is {name} and I am {age} years old."
print(message)
```
**Output:**
```
Hello, my name is Alice and I am 25 years old.
```

#### Example 3: Useful String Methods
Methods are special functions that belong to data types.
```python
text = "  python code  "
print(text.strip())      # Removes leading/trailing spaces -> "python code"
print(text.upper())      # Converts to uppercase -> "  PYTHON CODE  "
print(text.replace("code", "programming"))  # -> "  python programming  "
```

### ⚠️ Common Mistakes:

#### ❌ Mistake 1: Trying to change characters in place (Strings are Immutable!)
```python
word = "Python"
word[0] = "J"  # ❌ TypeError: 'str' object does not support item assignment
```
**✅ Correct:** You must create a new string variable.
```python
word = "Python"
new_word = "J" + word[1:]
print(new_word)  # "Jython"
```

### 🧪 Practice Problems:
1. **Reverse String:** Given the string `text = "learning"`, print it backward using a slice step.
2. **String Interpolation:** Create variables `item = "laptop"`, `price = 799.99`. Print the string: `"The laptop costs $799.99."` using an f-string.

---

## 📘 LESSON 1.6: Input/Output: print() and input()

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_user_input.asp
- CS50P: Week 0

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
* **Output:** We use `print()` to display output.
* **Input:** We use `input()` to get information from the user.

**🚨 IMPORTANT:** The `input()` function **always** reads user input as a **string** (`str`), even if they type a number.

### 📝 Basic Examples:

```python
name = input("Enter your name: ")
print(f"Hello, {name}!")
```

### ⚠️ Common Mistakes:

#### ❌ Mistake 1: Doing math with input strings
```python
age = input("Enter your age: ")
years_left = 100 - age  # ❌ TypeError: unsupported operand type(s) for -: 'int' and 'str'
```
**Why it's wrong:** `age` is a string (e.g. `"25"`). You cannot subtract a string from an integer!
**✅ Correct:** You must convert the string input to an integer using `int()` (see next lesson).
```python
age = int(input("Enter your age: "))
years_left = 100 - age
print(f"You will turn 100 in {years_left} years.")
```

### 🧪 Practice Problems:
1. **User City:** Ask the user for their favorite city and print `"I would love to visit [city]!"`

---

## 📘 LESSON 1.7: Type Conversion: Implicit and Explicit

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_type_casting.asp
- Real Python: "Type Conversion in Python"

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
Sometimes you need to change data from one type to another.
- **Implicit Conversion:** Python converts values automatically (e.g., adding an integer to a float turns the result into a float).
- **Explicit Conversion (Type Casting):** You force the conversion using functions like `int()`, `float()`, `str()`, or `bool()`.

### 📝 Basic Examples:

#### Example 1: Implicit conversion
```python
a = 10     # int
b = 3.5    # float
result = a + b
print(result)
print(type(result))  # Automatically becomes float
```
**Output:**
```
13.5
<class 'float'>
```

#### Example 2: Explicit conversion (Type Casting)
```python
price_str = "19.99"
price_float = float(price_str)
print(price_float + 5.00)  # Now we can do math!
```
**Output:**
```
24.99
```

### 🧪 Practice Problems:
1. **Integer Adder:** Write a program that asks the user for two numbers, converts them to integers, adds them, and prints the result.

---

## 📘 LESSON 1.8: Comments and Docstrings

### 📚 References:
- W3Schools: https://www.w3schools.com/python/python_comments.asp
- Real Python: "Documenting Python Code"

### 🎯 Difficulty Level: Beginner

### 💡 Explanation:
Writing readable code is as important as writing working code. Comments are annotations meant to explain the code logic to other developers (or your future self) and are ignored by Python.

- **Comments:** Start with `#`. Used for short, single-line explanations.
- **Docstrings (Documentation Strings):** Triple-quoted strings (`"""..."""`) placed at the top of scripts or functions. Used to explain the overall purpose of a file or code block.

### 📝 Examples:

```python
"""
This script computes the area of a circle.
Input: radius of the circle
Output: area value printed to console
"""

pi = 3.14159  # Value of Pi

# Get the radius from user
radius = float(input("Enter radius: "))

# Calculate area
area = pi * (radius ** 2)

print(f"The area is {area}")
```

---

## 🛠️ MODULE 1 MINI PROJECT: Personal Info Card Generator

### Goal:
Build a command-line program that gathers user inputs and generates a beautifully formatted "ID Card" using text character borders.

### Requirements:
1. Prompt the user for:
   - Name
   - Age
   - Favorite Programming Language
   - A short quote or motto
2. Validate that the age is numeric and convert it to an integer.
3. Compute the year the user was born based on the current year (assume 2026).
4. Print the ID Card inside a box drawn with characters like `*`, `-`, and `|`.

### Solution Code:
```python
# Personal Info Card Generator

# Get inputs
name = input("Enter your full name: ").strip()
age_str = input("Enter your age: ").strip()
fav_lang = input("Enter your favorite programming language: ").strip()
quote = input("Enter a short quote or motto: ").strip()

# Type conversion
age = int(age_str)
birth_year = 2026 - age

# Print card
print("\n" + "*" * 42)
print("*       ✨ PERSONAL PROFILE CARD ✨       *")
print("*" + "-" * 40 + "*")
print(f"| Name      : {name:<26} |")
print(f"| Birth Year: {birth_year:<26} |")
print(f"| Language  : {fav_lang:<26} |")
print(f"| Quote     : \"{quote:<24}\" |")
print("*" * 42 + "\n")
```

---

## 📊 MODULE 1 PROGRESS CHECK

### ✅ Self-Assessment Quiz
1. What does `input()` return? (Always a string)
2. How do you raise $3$ to the power of $4$ in Python? (`3 ** 4`)
3. Which function checks the type of a value? (`type()`)
4. How do you start a comment line? (With a `#` symbol)

---

## 🎉 MODULE 1 COMPLETE!
### 📈 Progress: Module 1 of 10 complete (10%)
### ⏭️ Next Steps:
**→ Continue to [Module 2: Control Flow](./module-02-control-flow.md)** where we will make decisions using if-else statements and write loops to repeat actions!
