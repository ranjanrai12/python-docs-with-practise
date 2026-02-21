## Conditionals and Booleans - If, Else, and Elif Statements

Conditionals allow a program to **make decisions.**
They run specific code **only if a condition is True.**

Python uses:

- if
- elif
- else

### Boolean Values

Python uses two Boolean values:

```py
True
False
```

### Basic if Statement

```py
if True:
    print("Condition was True") # ✔ Runs because condition is True.
if False:
    print("This will not print") # ❌ Does not run.

```

### Using Variables in Conditions

```py
language = "Python"

if language == "Python":
    print("Language is Python")

```

== → checks equality

= → assigns value

### 🔹 Comparison Operators

| Operator | Meaning               |
| -------- | --------------------- |
| `==`     | Equal                 |
| `!=`     | Not equal             |
| `>`      | Greater than          |
| `<`      | Less than             |
| `>=`     | Greater or equal      |
| `<=`     | Less or equal         |
| `is`     | Same object in memory |

### if – else

```py
language = "Java"

if language == "Python":
    print("Language is Python")
else:
    print("No Match")

```

### if – elif – else

Used when checking multiple conditions.

```py
language = "Java"

if language == "Python":
    print("Language is Python")
elif language == "Java":
    print("Language is Java")
else:
    print("No Match")

```

### Logical Operators

- **AND**: Both must be True

```py
user = "admin"
logged_in = True

if user == "admin" and logged_in:
    print("Admin Page")
else:
    print("Bad Credentials")

```

- **OR**

```py
if user == "admin" or logged_in:
    print("Admin Page")

```

- **NOT**

```py
logged_in = False

if not logged_in:
    print("Please log in")
else:
    print("Welcome")

```

### == vs is

**Equality (==)**: Checks values.

**Identity (is)**: Checks memory location.

```py
a = [1,2,3]
b = [1,2,3]

print(a == b)   # True
print(a is b)   # False

```

Same memory:

```py
b = a
print(a is b)   # True

```

### 🔹 Using id() to See Memory

```py
print(id(a))
print(id(b))

# Same ID → same object
```

### What Python Treats as FALSE

These evaluate to `False`:

- False
- None
- 0
- 0.0
- "" (empty string)
- [] (empty list)
- () (empty tuple)
- {} (empty dictionary)

Everything else → `True`

**Example**

```py
condition = ""

if condition:
    print("True")
else:
    print("False")

# Output: False
```

### Practical Use

```py
# Instead of:
if len(my_list) == 0:

# You can write:
if not my_list:

# Cleaner and Pythonic ✅
```
