class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def calculate_average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def display(self):
        print("Name:", self.name)
        print("Grades:", self.grades)
        print("Average:", self.calculate_average())
      
# Example usage
s1 = Student("Hareem")
s1.add_grade(85)
s1.add_grade(90)
s1.add_grade(78)

s1.display()
