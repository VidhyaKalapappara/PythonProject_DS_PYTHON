#3.Grade Evaluator

# Define grade(mark)
# 90-100 → "A"
# 75-89 → "B"
# 50-74 → "C"
# Below 50 → "Fail"
# Print "Your grade is {grade}"

# def grade_eva(mark):
#     if 90<=mark<=100:
#         grade="A"
#     elif 75<=mark<90:
#         grade="B"
#     elif 50<=mark<75:
#         grade="C"
#     elif mark<50:
#         grade="fail"
#     else:
#         grade='invalid grade'
#     return grade
# print(grade_eva(200))



def grade_eva(mark):
    if 90<=mark<=100:
        grade="A"
    elif 75<=mark<90:
        grade="B"
    elif 50<=mark<75:
        grade="C"
    elif mark<50:
        grade="fail"
    else:
        grade='invalid grade'
    print(f"you grade is {grade}")
grade_eva(200)