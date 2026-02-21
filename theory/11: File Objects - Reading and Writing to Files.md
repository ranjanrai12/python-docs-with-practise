## Python File Handling

Python provides built-in tools to read, write, append, and copy files safely and efficiently.

### Opening a File

```py
f = open("test.txt", "r")
```

But best practice is to use a context manager (with):

```py
with open("test.txt", "r") as f:
    pass

```

✅ Automatically closes file

✅ Prevents memory leaks

✅ Handles errors safely

### 🔹 File Modes

| Mode   | Meaning           |
| ------ | ----------------- |
| `"r"`  | Read              |
| `"w"`  | Write (overwrite) |
| `"a"`  | Append            |
| `"r+"` | Read & Write      |
| `"rb"` | Read Binary       |
| `"wb"` | Write Binary      |

### 🔹 Reading a File

**1️⃣ Read Entire File**

```py
with open("test.txt", "r") as f:
    content = f.read()
    print(content)

```

**2️⃣ Read Line by Line (Memory Efficient)**

```py
with open("test.txt") as f:
    for line in f:
        print(line, end="")

```

Best for large files.

**3️⃣ Read One Line**

```py
with open("test.txt") as f:
    line = f.readline()
    print(line)

```

**4️⃣ Read All Lines as List**

```py
with open("test.txt") as f:
    lines = f.readlines()
    print(lines)

```

### 🔹 Reading File in Chunks (Very Large Files)

```py
with open("test.txt") as f:
chunk_size = 100
content = f.read(chunk_size)

    while len(content) > 0:
        print(content)
        content = f.read(chunk_size)
```

Reads file piece-by-piece.

### 🔹 File Cursor Position

```py
f.tell()   # current position
f.seek(0)  # move to beginning

```

Example:

```py
with open("test.txt") as f:
    print(f.read(10))
    f.seek(0)
    print(f.read(10))

```

### 🔹 Writing to a File

```py
with open("test2.txt", "w") as f:
    f.write("Hello World")

```

⚠ Overwrites existing content.

### 🔹 Appending to File

```py
with open("test2.txt", "a") as f:
    f.write("\nNew Line Added")

```

Adds at end.

### 🔹 Copy Text File

```py
with open("test.txt", "r") as rf:
    with open("copy.txt", "w") as wf:
        for line in rf:
            wf.write(line)

```

### 🔹 Binary Files (Images, Videos, PDFs)

Must use **binary mode:**

```py
with open("image.jpg", "rb") as rf:
    with open("image_copy.jpg", "wb") as wf:
        for chunk in rf:
            wf.write(chunk)

```

### 🔹 Copy Large Binary File in Chunks

```py
chunk_size = 4096

with open("image.jpg", "rb") as rf:
    with open("copy.jpg", "wb") as wf:
        chunk = rf.read(chunk_size)

        while chunk:
            wf.write(chunk)
            chunk = rf.read(chunk_size)

```

### 🔹 Common Errors & Fixes

| Error                | Cause                      | Fix              |
| -------------------- | -------------------------- | ---------------- |
| FileNotFoundError    | File path wrong            | Check path       |
| UnsupportedOperation | Wrong mode                 | Use correct mode |
| UnicodeDecodeError   | Binary file opened as text | Use `rb`         |

### 🧠 Best Practices

✔ Always use **with open()**

✔ Use chunk reading for big files

✔ Use binary mode for images

✔ Never forget file modes
