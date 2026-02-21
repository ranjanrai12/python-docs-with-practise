# TODO: ask chatgpt what is the purpose of pass

# def student_info(*args, **kwargs):
#     print(args)
#     print(kwargs)

# student_info('Math', 'Physi', name = 'john', age = 32)






# courses = ["Math", "Art"]
# info = {"name": "John", "age": 22}

# student_info(*courses, **info)

# # print("Unpacking postion args", *courses)
# # print("Unpacking keywords args", **info)


# 1️⃣ Simple Greeting

def greeting():
    print('Hello, Welcome!')

greeting()

# 2️⃣ Function with Parameter
def greet_user(name):
    print(f"Hello {name}")

greet_user('Ranjan')

# 3️⃣ Return a Value

def add(a, b):
    return a + b

print("Sum is:", add(5, 3))

# 4️⃣ Even or Odd)

def check_even(num):
    if num % 2 == 0:
        return f"{num} is Even"
    return f"{num} is Odd"

print(check_even(5))

# 5️⃣ Square of Number

def square(n):
    return f"{n} of square is {n*n}"

print(square(4))

# 6️⃣ Maximum of Two Numbers

def find_max(*numbers):
    return max(*numbers)

print(find_max(5,8,9))

# 7️⃣ Age Checker
def can_vote(age):
    if age >= 18:
        return "You are Eligible to Vote"
    return "You are not Eligible to Vote"

print(can_vote(17))

# 8️⃣ Count Vowels

def count_vowels(word):
    count = 0
    for char in word:
        if char.lower() in 'aeiou':
            count += 1
    return count

print("Count of vowel is", count_vowels('python'))

# 9️⃣ Reverse String

def reverse_string(value):
    reverse = ''
    for i in range(len(value)-1, -1, -1):
        reverse += value[i]
    return reverse


print(reverse_string('hello'))

# 🔟 Default Parameter
def greet(name="Guest"):
    return f"Hello, {name}"

print(greet())