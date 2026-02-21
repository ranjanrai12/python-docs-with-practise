## 🔹 What is a Function

A function is a block of reusable code that performs a specific task.

Instead of repeating code again and again, you write it once inside a function and call it whenever needed.

**🔹 Creating a Function**

```py
def hello_func():
```

- `def` → keyword used to define a function
- `hello_func` → function name
- `()` → parentheses for parameters
- Indented block → function body

**🔹 Calling a Function**

```py
hello_func()
```

⚠️ Without parentheses i.e `()`, the function will NOT run.

```py
hello_func      # does NOT execute
hello_func()    # executes

```

**Empty Function Using pass**

```py
def my_func():
    pass # Used when you plan to write code later.
```

### 🔹 Why Functions Are Important (DRY Principle)

**DRY = Don’t Repeat Yourself**

Instead of:

```py
print("Hello")
print("Hello")
print("Hello")

```

Use:

```py
def greet():
    print("Hello")

greet()
greet()
greet()

```

Change once → reflected everywhere.

### 🔹 Returning Values from Functions

```py
def hello_func():
    return "Hello Function"

print(hello_func())

# Output
#Hello Function
```

### Function with Parameters (Arguments)

```py
def greet(greeting):
    return f"{greeting} Function"

print(greet("Hi"))

# Hi Function
```

**🔹 Multiple Parameters**

```py
def greet(greeting, name):
    return f"{greeting}, {name}"

print(greet("Hello", "Ranjan"))

# Output
# Hello, Ranjan
```

**🔹 Default Parameter Value**

```py
def greet(greeting, name="User"):
    return f"{greeting}, {name}"

print(greet("Hello"))

# Output:
# Hello, User

```

**🔹 Positional vs Keyword Arguments**

```py
greet("Hello", "John")         # positional
greet(greeting="Hello", name="John")   # keyword
```

**🔹 Variable Scope**

Variables inside a function are **local**:

```py
def test():
    x = 10

print(x)   # ERROR

```

#### 🔹 Using `*args` (Multiple Positional Arguments)

```py
def student_info(*args):
    print(args)

student_info("Math", "Science", "English")

# Output:
# ('Math', 'Science', 'English')

```

Stored as a **tuple**.

#### 🔹 Using `**kwargs` (Multiple Keyword Arguments)

```py
def student_info(**kwargs):
    print(kwargs)

student_info(name="John", age=22)

# Output:
# {'name': 'John', 'age': 22}

```

Stored as a **dictionary**.

#### 🔹 Using `*args` and `**kwargs` Together

```py
def student_info(*args, **kwargs):
    print(args)
    print(kwargs)

student_info("Math", "Art", name="John", age=22)

```

**🔹 Unpacking Lists and Dictionaries**

```py
courses = ["Math", "Art"]
info = {"name": "John", "age": 22}

student_info(*courses, **info)

```

**🔹 Example: Leap Year Function**

```py
def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


print(is_leap(2020))

# Output: True
```

**🔹 Days in Month Program**

```py
month_days = [0,31,28,31,30,31,30,31,31,30,31,30,31]

def days_in_month(year, month):
    if month < 1 or month > 12:
        return "Invalid Month"

    if month == 2 and is_leap(year):
        return 29

    return month_days[month]

print(days_in_month(2017, 2)) # 28
print(days_in_month(2020, 2)) # 29

```

### ✅ Key Takeaways

✔ Functions reduce repetition

✔ Use return to send result back

✔ Parameters allow flexibility

✔ `*args` → tuple of values

✔ `**kwargs` → dictionary of values

✔ Docstrings help document code
