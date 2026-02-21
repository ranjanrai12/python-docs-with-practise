## 9: Import Modules and Exploring The Standard Library

### What is a Module?

A **module** is a Python file that contains:

- Variables
- Functions
- Classes
- Executable statements

```py
# my_module.py

print("Imported my_module")

test = "Test String"

def find_index(search_list, target):
    """Find the index of a value in a list"""
    for i, value in enumerate(search_list):
        if value == target:
            return i
    return -1

```

**Importing a Module**

```py
import my_module

# Use items inside the module using dot notation:
index = my_module.find_index(courses, "Math")

```

**Using Alias (Short Name)**

Helpful when module names are long.

```py
import my_module as mm
index = mm.find_index(courses, "Math")
```

**Import Specific Functions or Variables**

```py
from my_module import find_index

index = find_index(courses, "Math")
```

**Import Multiple Items**

```py
from my_module import find_index, test
```

**Alias Specific Import**

⚠️ Use readable aliases only.

```py
from my_module import find_index as fi

fi(courses, "Math")

```

**🚫 Avoid This (Not Recommended)**

```py
from my_module import *
```

Why avoid?

- Hard to know where functions came from

- Debugging becomes difficult

- Can overwrite existing names

### How Python Finds Modules

Python searches in order:

- Current script directory
- Paths in environment variable **PYTHONPATH**
- Standard Library
- Site-packages (installed packages)

```py
import sys
print(sys.path)

```

**Manually Add a Folder to Module Path (Temporary)**

```py
import sys
sys.path.append("C:/Users/Name/Desktop/my_modules")

```

Then:

```py
import my_module

```

**Better Way: Set PYTHONPATH (Permanent)**

On Mac/Linux (Terminal)

```bash
nano ~/.bash_profile
```

Add:

```bash
export PYTHONPATH="/Users/name/Desktop/my_modules"
```

Restart terminal.

### 📦 Python Standard Library

Python comes with many built-in modules.

- **🎲 Random Module**

  ```py
  import random
  random.choice(my_list)

  ```

- **➗ Math Module**

  ```py
  import math
  math.radians(90)
  math.sin(value)

  ```

- **📅 DateTime Module**

  ```py
  from datetime import date
  today = date.today()
  ```

- **📆 Calendar Module**
  ```py
  import calendar
  calendar.isleap(2024)
  ```
- **🖥 OS Module**

  ```py
  import os
  os.getcwd()
  ```

**📍 Find Location of Any Module**

```py
import os
print(os.__file__)
```
