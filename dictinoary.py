student = {
    'name': 'Ranjan',
    'age': 32,
}
# student['phone'] = '01983467758'

student.update({
    'phone': '0287t34589',
    'name': 'Shyam'
})


# 1️⃣ Create dictionary of employee (id, name, salary)
employee = {
    "id": 923,
    "name": "Ranjan",
    "salary": 923847
}
print(employee)

# 2️⃣ Update salary
employee["salary"] = 3437534
print(employee)

# 3️⃣ Remove id
del employee["id"]
print(employee)

# 4️⃣ Print all keys and values
for key, value in employee.items():
    print(key, value)
