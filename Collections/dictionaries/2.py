# # 9. Create a nested dictionary for two students with keys: name, marks, and pass/fail
# # Example: students = {
#     "stu1": {"name": "Asha", "marks": 78, "status": "Pass"},
#     "stu2": {"name": "Manu", "marks": 45, "status": "Fail"}
# }
# # Task: Print the marks of Manu
students = {
    "stu1": {"name": "Asha", "marks": 78, "status": "Pass"},
    "stu2": {"name": "Manu", "marks": 45, "status": "Fail"}
}
for i in students.values():
    if i['name']=='Manu':
        print(i['marks'])
