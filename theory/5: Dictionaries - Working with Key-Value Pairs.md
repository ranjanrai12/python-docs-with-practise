## Beginner Friendly Guide

A dictionary stores data in key–value pairs.

```py
Key → Identifier
Value → Actual data
```

### Creating a Dictionary

```py
student = {
    "name": "John",
    "age": 25,
    "courses": ["Math", "Computer Science"]
}
```

**Characteristics:**

- Keys are unique
- Values can be any data type
- Keys are usually strings or numbers

### Printing Dictionary

```py
print(student)

#output
{'name': 'John', 'age': 25, 'courses': ['Math', 'Computer Science']}

```

### Accessing Values

- **Using square brackets:**

```py
print(student["name"])
print(student["courses"])

# Accessing Missing Key (Error)
print(student["phone"]) # ❌ KeyError: 'phone'

```

- **Safe Access Using `get()`**

```py
print(student.get("name")) # john
print(student.get("phone")) # None

# Provide the default value
print(student.get("phone", "Not Found")) # Not Found
```

### Adding New Key–Value Pair

```py
student["phone"] = "5555555"

```

### Updating Existing Value

```py
student["name"] = "Jane"
```

### Updating Multiple Values

```py
student.update({
    "name": "Jane",
    "age": 26,
    "phone": "5555555"
})

```

### Deleting Items

```py
del student["age"]

```

### Using pop() (Removes & Returns)

```py
age = student.pop("age")
print(age)

```

### Length of Dictionary

```py
print(len(student))
# Returns number of keys.
```

### Get All Keys

```py
print(student.keys())
```

### Get All Values

```py
print(student.values())
```

### Get Key–Value Pairs

```py
print(student.items())
```

### Looping Through Dictionary

- **Only Keys**

```py
for key in student:
    print(key)

```

- **Keys and Values**

```py
for key, value in student.items():
    print(key, value)

```
