import sys
# print("Hello World" + ' ' + 'asdasd', 234, '234',  end = ', ')

# this is comment command inside the python
# print('Ranjan This Side')

# Comments
# print('''Hello's how are you''')

# Example 1
message = 'Hello World'

# print(message[5: ])

# print(message.upper())

# print(len(message))

# print(message.find('World'))

# if len(message) < 13:
# print(message[11])
# print(len(message))
print(message.center(20, '*'))


print(message[::2])

# greet = 'Hello'

# name = 'Ranjan'

# message = f"{greet} {name} how are you"

# print(message)
# help(str)

#1: Print first and last character
# message = 'Hey john how are you'

# print(f"First character: {message[0]}")
# print(f"Last character:' {message[len(message) - 1]}")

#2: Count vowels in a string
# count = 0
# string = 'hello how are you'
# for char in string:
#     if char.lower() in 'aeiou':
#         count = count + 1


# print(f"Count: {count}")

# 3: Reverse a string
# message = 'Hey john how are you'

# print(message[::-1])

# 4️: Replace spaces with dashes
# message = 'Hey john how are you'
# print(message.replace(' ', '-'))

# 5️: Create greeting using f-string
# name = 'john'
# message = 'how are you'

# print(f"Hey {name} {message}")


# text = "hello how are you"
# print(text.title())


# word = "madam"

# print(word == word[::-1])

# sentense = 'Python is a very powerful'
# word = sentense.split()
# print(max(word, key=len))


# num1 = '345'
# num2 = '342'

# print(int(num1) + int(num2))

courses = ['Math', 'Physics']

courses.append('Hindi')
courses.insert(0, 'Social Science')
courses.extend(['Comp Science', 'Chemestry'])

# Removing
data = courses.pop()
# print('DATA', data)

print('Before Sorting', courses)

# Sorting
# sortedCourse = sorted(courses)
# print('Sorted Course', sortedCourse)


# print('After Sorting', courses == sortedCourse)



# print(courses.index('Math'))

# for index, course in enumerate(courses, start = 1):
#     print(index, course)

# coursesData = ' - '.join(courses)
# print(coursesData.split(' - '))

# Mutable
courses = ['Math', 'Physics', 'CS']

newCourses = courses

courses[0] = 'Bio'
print('newCourses', newCourses)

tupleCourse = ('Math', 'Physics', 'CS')
newTupleCourse = tupleCourse


print('newTupleCourse', newTupleCourse)

setCourses = {'Math', 'Physics', 'CS'}
newSetCourses = {'Bio', 'Social Science'}

print(setCourses.union(newSetCourses))


#1: Create a list of 5 numbers and print only even numbers
numbers_list = [1,34,12,56,23]

evenList = []
for item in numbers_list:
    if item % 2 == 0:
        evenList.append(item)
print('evenList', evenList)

#2: Convert a sentence into a list of words
sentence = 'Hello how are you?'
list_of_words = sentence.split(' ')
print('list_of_words', list_of_words)

#3: Remove duplicates from a list using a set
duplicates_list = ['Math', 'Physics', 'It', 'Math']
unique_list = set(duplicates_list)
print('unique_list', unique_list)

#4: Sort numbers in descending order
marks_result = [12,55,88,32]
reverse_result = sorted(marks_result, reverse = 1)
print('marks_result', reverse_result)


# 1️⃣ Count vowels in a sentence
vowelsCount = 0
sentence = 'Hello how are you'

for char in sentence:
    if char.lower() in 'aeiou':
        vowelsCount+=1

print(vowelsCount)
# 2️⃣ Find largest number from a list
num_list = [234,234,12,786,123]
largest_number = max(num_list)
print(largest_number)
# 3️⃣ Check if a word is palindrome
word = 'mala'
reverse_word = word[::-1]
print(word == reverse_word)
# 4️⃣ Merge two lists without duplicates

first_list = [1,2,5,4]
second_list = [5,3,2,1]

first_list.extend(second_list)
print(set(first_list))