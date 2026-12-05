
class Student:
    total = 0
    def __init__(self, name):
        self.name = name
        Student.total += 1



    def count(self):
        print(f"Student count:, {self.total}")

s1 = Student ("Ali")
s2 = Student("Hadia")
s3 = Student("Ahmed")


s1.count()
s2.count()
s3.count()
