# 1️⃣ Print numbers from 1 to 10

# Approach 1
for num in range(1, 11):
    print(num)

# 2️⃣ Print only even numbers from 1 to 20
for num in range(1, 21):
    if(num % 2 == 0):
        print(num)

# 3️⃣ Print each character of a string

text = "Python"

for char in text:
    print(char)

# 4️⃣ Count vowels in a string
vowels = 'aeiou'
sentence = "hello how are you"

count =0
for char in sentence:
    if char.lower() in vowels:
        count += 1

print("Vowels Count", count)

# 5️⃣ Find sum of numbers in a list

numbers = [10, 20, 30, 40]

# Approach 1
print("Sum", sum(numbers))

# Approach 2
sum = 0
for num in numbers:
    sum += num

print("Sum", sum)

# 6️⃣ Find largest number in a list (without using max())

numbers = [5, 12, 3, 55, 9]

max = numbers[0]

for val in numbers:
    if val > max:
        max = val

print("Max", max)

# 7️⃣ Reverse a string using loop

word = "python"

reverse_word = ''

index = len(word) - 1

# while index >= 0:
#     reverse_word += word[index]
#     index -= 1

# print(reverse_word)

# Using for loop 
for i in range(index, -1, -1):
    reverse_word += word[i]

print("Reverse Word is:", reverse_word)

# 8️⃣ Print multiplication table of a number

num = 5

for i in range(1, 11):
    print(num * i)

# 9️⃣ Count how many even and odd numbers

numbers = [1,2,3,4,5,6,7]
even = 0
odd = 0

for num in numbers:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even:", even)
print("Odd:", odd)

# 🔟 Check if a word is palindrome
word = "madam"
reverse_word = ''

for i in range(len(word) -1, -1, -1):
    reverse_word += word[i]

if(word == reverse_word):
    print("Word is palindrome")
else:
    print("Word is not palindrome")
