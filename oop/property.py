class Student:
    def __init__(self, phy, che, math):
        self.phy = phy
        self.che = che
        self.math = math
        # self.percentage = str((self.phy + self.che + self.math) / 3) + '%'

    # def calculate_percentage(self):
    #     self.percentage = str((self.phy + self.che + self.math) / 3) + '%'

    @property
    def percentage(self):
        return str((self.phy + self.che + self.math) / 3) + '%'

stu = Student(98, 97, 99)
print(stu.percentage)

stu.phy = 86
print(stu.percentage)

