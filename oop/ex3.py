
class Student:
    def __init__(self, name,marks):
        self.name = name
        self.marks = marks
        

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        if self.average() >= 80:
            print("grade A")
        if self.average() >= 70:
            print("grade B")
        if self.average() >= 60:
            print("grade C")
        else:
            print("F")


    def report(self):
        print(f"The student name is {self.name}, has average of {self.average()}, and has grade {self.grade()}")



st1 = Student("Hadia", [20,50,60,70])
print (st1.report())