## Python Numbers (Integers & Floats)

### Numeric Data Types

- **Whole numbers:** Whole numbers:

  ```py
  num = 3
  print(type(num))     # <class 'int'>
  ```

- **Float (float):** Decimal numbers:

  ```py
  num = 3.14
  print(type(num))    # <class 'float'>
  ```

### Arithmetic Operators

| Operator | Meaning        | Example  | Result |
| -------- | -------------- | -------- | ------ |
| `+`      | Addition       | `3 + 2`  | 5      |
| `-`      | Subtraction    | `3 - 2`  | 1      |
| `*`      | Multiplication | `3 * 2`  | 6      |
| `/`      | Division       | `3 / 2`  | 1.5    |
| `//`     | Floor Division | `3 // 2` | 1      |
| `**`     | Power          | `3 ** 2` | 9      |
| `%`      | Modulus        | `3 % 2`  | 1      |

### Modulus (Even / Odd Check)

```py
num = 4

if num % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### Order of Operations

```py
print(3 * 2 + 1)      # 7
print(3 * (2 + 1))    # 9
```

### Incrementing Values

```py
# Long Form
num = 1
num = num + 1

# Shorthand
num += 1
num *= 10
num -= 2
num /= 2
```

### Built-in Numeric Functions

- **Absolute Value**

  ```py
  print(abs(-3))   # 3
  ```

- **Rounding**
  ```py
  print(round(3.75))      # 4
  print(round(3.75, 1))   # 3.8
  ```

### Comparison Operators

| Operator | Meaning          |
| -------- | ---------------- |
| `==`     | Equal            |
| `!=`     | Not Equal        |
| `>`      | Greater Than     |
| `<`      | Less Than        |
| `>=`     | Greater or Equal |
| `<=`     | Less or Equal    |

Example:

```py
num1 = 3
num2 = 2

print(num1 == num2)   # False
print(num1 > num2)    # True
```

### Strings That Look Like Numbers

```py
num1 = "100"
num2 = "200"

print(num1 + num2)   # 100200 ❌

```

### Casting (Type Conversion): Convert string → integer:

```py
num1 = int(num1)
num2 = int(num2)

print(num1 + num2)   # 300

# Other conversions
float("3.5")
str(10)
```
