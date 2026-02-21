## What is a String?

A **string** is a sequence of characters used to represent text.

```py
message = 'Hello World'
print(message)

```

Both are valid 'Single quotes' "Double quotes"

### Variable Naming Convention

- Use lowercase
- Use underscore for multiple words

### Quotes Inside Strings

- message = 'Bobby's World' # ❌ Error

- **Solution 1** – Escape Character

  ```py
  message = 'Bobby\'s World'
  ```

- **Solution 2** – Use Double Quotes

  ```py
  message = "Bobby's World"
  ```

### Multi-Line Strings

- Use triple quotes:

  ```py
  message = """Bobby was a good
  cartoon in the 1990s"""
  ```

### Length of String

```py
message = "Hello World"
print(len(message))    # 11
```

### Access Characters (Indexing)

```py
message = "Hello World"

print(message[0])    # H
print(message[10])   # d

print(message[11])  # IndexError: string index out of range
```

### String Slicing

**Format:**

```py
string[start:stop]
(start included, stop excluded)
```

```py
message = "Hello World"

print(message[0:5])   # Hello
print(message[:5])    # Hello
print(message[6:])    # World

```

### Common String Methods

- **Lowercase**
  ```py
  message = "Hello World"
  message.lower()
  ```
- **Uppercase**

  ```py
  message.upper()
  ```

- **Count Characters**
  ```py
  message.count('l') # 3
  message.count('Hello') # 1
  ```
- **Find Index**
  ```py
  message.find('World')     # 6
  message.find('Python')    # -1
  ```
- **Replace Text**

  Strings are immutable → replacement returns new string.

  ```py
  message = "Hello World"
  new_message = message.replace("World", "Universe")
  print(new_message)
  ```

- **String Concatenation**

  ```py
  greeting = "Hello"
  name = "Michael"

  message = greeting + ", " + name
  ```

- **String Formatting (format method)**
  ```py
  message = "{}, {}. Welcome!".format(greeting, name)
  ```
- **f-Strings (Python 3.6+)**

  ```py
  message = f"{greeting}, {name}. Welcome!"

  message = f"{greeting}, {name.upper()}. Welcome!"
  ```

- **Explore Available Methods**

  Shows all methods.

  **dir()**

  ```py
  dir()
  ```

  **help()**

  ```py
  help(str)
  help(str.lower)
  ```
