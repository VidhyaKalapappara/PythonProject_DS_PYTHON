# Create a class *EmployeeExperience* with constructor values:
# * employee name
# * joining year
# * current year
# Add a method to calculate the number of years of experience.
class EmployeeExperience:
    def __init__(self,emp_name,joi_year,cur_year):
        self.emp_name=emp_name
        self.join_year=joi_year
        self.cur_year=cur_year
    def calc_experience(self):
        print(f'year of experience of {self.emp_name} is :{self.cur_year-self.join_year}')
e1=EmployeeExperience('jay',2000,2025)
e1.calc_experience()