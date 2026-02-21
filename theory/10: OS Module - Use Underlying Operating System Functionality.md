## OS Module - Use Underlying Operating System Functionality

### What is the OS Module?

The os **module** allows Python programs to interact with the **operating system**.

It is a **built-in module** → no installation needed.

#### Explore Available Methods

To see all functions inside `os:`

```py
print(dir(os))
# This shows everything the module provides.
```

**Get Current Working Directory**
➡ Returns the folder where your script is running.

```py
print(os.getcwd())
```

**Change Directory**
➡ Moves your script execution to another folder.

```py
os.chdir("C:/Users/Desktop")
print(os.getcwd())
```

**List Files & Folders**
➡ Shows all files and folders in the current directory.

```py
print(os.listdir())
```

**Create Directories**

- **Create Single Folder**
  ```py
  os.mkdir("Demo")
  ```
- **Create Nested Folders**

  ✔ makedirs() creates parent folders automatically.

  ```py
  os.makedirs("Demo/SubFolder")
  ```

  **Remove Directories**

- **Remove Single Folder**
  ```py
  os.rmdir("Demo")
  ```
- **Remove Folder Tree**

  ⚠ Folder must be empty.

  ```py
  os.removedirs("Demo/SubFolder")
  ```

**Rename Files / Folders**

```py
os.rename("old.txt", "new.txt")
```

**File Information (Stat)**

```py
info = os.stat("file.txt")
print(info.st_size)   # File size
print(info.st_mtime)  # Last modified time
```

**Convert Timestamp to Readable Date**

```py
from datetime import datetime

mod_time = os.stat("file.txt").st_mtime
print(datetime.fromtimestamp(mod_time))
```

**Traverse Folder Tree**
➡ Walks through every folder and file recursively.

```py
for path, dirs, files in os.walk("C:/Users/Desktop"):
print("Path:", path)
print("Directories:", dirs)
print("Files:", files)
```

**Environment Variables**
➡ Returns home directory path.

```py
print(os.environ.get("HOME"))
```

### Build Paths Safely (IMPORTANT)

Avoid manual string joining:

❌ `"C:/Users" + "file.txt"`

Use:

```py
file_path = os.path.join("C:/Users", "file.txt")
```

### Get File Name & Folder Name

```py
os.path.basename("/temp/test.txt")   # test.txt
os.path.dirname("/temp/test.txt")    # /temp
os.path.split("/temp/test.txt")
```

### Check Path Exists

```py
os.path.exists("test.txt")
```

### Check File or Folder

```py
os.path.isfile("test.txt")
os.path.isdir("Demo")
```

### Split File Extension

```py
os.path.splitext("photo.png")
# Output: ('photo', '.png')
```

### 🧠 Tip

Always use:

```py
os.path.join()
```

instead of manual path building.

### ✅ When to Use OS Module

✔ File automation

✔ Web backend file handling

✔ Log management

✔ Data processing scripts

✔ Deployment tools
