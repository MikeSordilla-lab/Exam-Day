# # Function
# def add(x, y):
#     return x + y
# print(add(1, 2))
#
# def full_name(first, last):
#     first = first.capitalize()
#     last = last.capitalize()
#     return first + " " + last
#
# print(full_name("mike", 'sordilla'))
#
#
#
# # Class
#
# class Student:
#
#     count = 0
#     total_gpa = 0
#
#     def __init__(self,name, gpa):
#         self.name = name
#         self.gpa = gpa
#         Student.count += 1
#         Student.total_gpa += gpa
#     def get_info(self):
#         return f"{self.name} {self.gpa}"
#
#     @classmethod
#     def get_count(cls):
#         return f"Total Student {cls.count}"
#
#     @classmethod
#     def total_average_gpa(cls):
#         return f"total average {cls.total_gpa / cls.count:.2f}"
#
#
#
# Student1 = Student("Mike", 4.0)
# Student2 = Student("Mark Ryan", 5.0)
# Student3 = Student("Marky", 4.0)
#
# print(Student1.get_info())
# print(Student.get_count())
# print(Student.total_average_gpa())
#
#
#
#
# def newFunc():
#     global m
#     m = "Mike"
# newFunc()
# print(m)
#
# user_input = input("Enter a sentence: ")
# target_word = input("Enter a word to check: ")
#
# if target_word in user_input:
#     print("word exist")
# else:
#     print("Not in the Sentence")


txt = "Hellow planet earth"

print(txt[-5:-1])