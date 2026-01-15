# # 5. Dictionary of employees with their details:
# employees = {
#     "emp1": {"name": "Ravi", "age": 30, "salary": 25000},
#     "emp2": {"name": "Meera", "age": 28, "salary": 30000}
# }
# # Task: Add a new employee "emp3" with name "Arun", age 26, salary 28000

employees = {
    "emp1": {"name": "Ravi", "age": 30, "salary": 25000},
    "emp2": {"name": "Meera", "age": 28, "salary": 30000}
 }
employees['emp3']={'name':'Ravi','age':26,'salary':28000}
#print(employees)
# 6. From the dictionary below, print the salary of "Meera"
# Use the same employees dictionary from question 5
for i in employees.values():
    if i['name']=='Meera':
        print('salary of meera is',i['salary'])
