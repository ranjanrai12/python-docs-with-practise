## Loops and Iterations - For/While Loops

Loops allow you to **repeat a block of code multiple times.**

Python mainly provides two loop types:

- `for` loop

- `while` loop

### For Loop

**1: Iterating over a sequence**

Used to loop through items such as lists, strings, or ranges.

```py
nums = [1, 2, 3, 4, 5]

for num in nums:
    print(num)

```

**2. break Statement**

Stops the loop immediately when a condition is met.

```py
# Stop when number is 3
nums = [1, 2, 3, 4, 5]

for num in nums:
    if num == 3:
        print("Found")
        break
    print(num)

"""
1
2
Found
"""
```

**3. continue Statement**

Skips the current iteration and moves to the next one.

```py
nums = [1, 2, 3, 4, 5]

for num in nums:
    if num == 3:
        print("Found")
        continue
    print(num)

    """
        1
        2
        Found
        4
        5
    """
```

**4. Nested Loop (Loop inside another loop)**

Used to generate combinations.

```py
nums = [1, 2, 3]

for num in nums:
    for letter in "ABC":
        print(num, letter)
"""
1 A
1 B
1 C
2 A
2 B
2 C
3 A
3 B
3 C

"""
```

**5. range() Function**

Used when you want to loop a specific number of times.

👉 range(start, stop)

Stop value is **not included.**

```py
# Print 0 to 9

for i in range(10):
    print(i)

# Print 1 to 10
for i in range(1, 11):
    print(i)

```

### While Loop

Runs while a condition is True.

```py
x = 0

while x < 10:
    print(x)
    x += 1

```

👉 Must update condition variable, or loop becomes infinite.

**Using break in while loop**

```py
x = 0

while True:
    if x == 5:
        break
    print(x)
    x += 1
"""
0
1
2
3
4
"""
```

**Infinite Loop**

```py
while True:
    print("Running...")

# Stops only if:
# Ctrl + C
```
