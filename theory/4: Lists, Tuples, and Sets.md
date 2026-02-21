## Lists, Tuples & Sets

| Type  | Ordered | Mutable | Allows Duplicates |
| ----- | ------- | ------- | ----------------- |
| List  | Yes     | Yes     | Yes               |
| Tuple | Yes     | No      | Yes               |
| Set   | No      | Yes     | No                |

### ✅ 1. Lists:

Lists store ordered collections of items.

- **Creating a List**
  ```py
  courses = ['history', 'math', 'physics', 'compy']
  print(courses)
  ```
- **Length of List**
  ```py
  print(len(courses))
  ```
- **Accessing Elements**
  ```py
  print(courses[0])     # First element
  print(courses[3])     # Fourth element
  print(courses[-1])    # Last element
  ```
- **Slicing Lists**

  ```py
  #First index is inclusive, second index is exclusive.

  print(courses[0:2])   # ['history', 'math']
  print(courses[:2])    # From start
  print(courses[2:])    # Till end
  ```

- **Adding Elements**

  ```py
  # Append (add at end)
  courses.append('art')
  ```

- **Insert (add at position)**

  ```py
  courses.insert(0, 'art')
  ```

- **Extend (add another list)**

  ```py
  courses2 = ['art', 'education']
  courses.extend(courses2)
  ```

- **Removing Elements**

  ```py
  courses.remove('math') # Remove by value
  courses.pop() # Remove last item

  #Capture removed value:
  popped = courses.pop()
  print(popped)
  ```

- **Sorting Lists**
  ```py
  courses.sort()                 # Ascending
  courses.sort(reverse=True)     # Descending
  ```
  - Without modifying original list:
    ```py
    sorted_courses = sorted(courses)
    ```
- **Useful Built-in Functions**

  ```py
  nums = [1, 5, 2, 4, 3]

  print(min(nums))
  print(max(nums))
  print(sum(nums))
  ```

- **Finding Index**
  ```py
  print(courses.index('compy'))
  ```
- **Membership Check**
  ```py
  print('math' in courses)   # True or False
  ```
- **Looping Through List**

  ```py
  for course in courses:
  print(course)

  # With Index
  for index, course in enumerate(courses):
    print(index, course)

  # Start index from 1:
  for index, course in enumerate(courses, start=1):
    print(index, course)
  ```

- **Join List into String**
  ```py
  course_str = ', '.join(courses)
  print(course_str)
  ```
- **Split String into List**

  ```py
  new_list = course_str.split(', ')
  print(new_list)
  ```

### ✅ 2. Tuples

Tuples are like lists but immutable (cannot be changed).

- **Creating Tuple**

```py
courses = ('history', 'math', 'physics')
# Trying to change value:
courses[0] = 'art'   # ❌ Error
```

**Use tuple when:**

- Data should not change
- You want safer, fixed values

### ✅ 3. Sets

Sets are: Unordered and No duplicates

- **Creating Set**

  ```py
  cs_courses = {'history', 'math', 'physics', 'compy'}
  # Duplicates automatically removed:
  {'math', 'math', 'physics'}  → {'math', 'physics'}

  # Membership Test (Fast)
  print('math' in cs_courses)
  ```

- **Set Operations**

```py
art_courses = {'history', 'math', 'art', 'design'}

# Common items
cs_courses.intersection(art_courses)

# Differences
cs_courses.difference(art_courses)

# Combine all
cs_courses.union(art_courses)

```

### ✅ Creating Empty Collections

```py
empty_list = []
empty_tuple = ()
empty_set = set()   # Important!

```

### 🧠 When to Use What?

| Scenario                    | Use   |
| --------------------------- | ----- |
| Changeable collection       | List  |
| Fixed values                | Tuple |
| Unique values / fast lookup | Set   |
