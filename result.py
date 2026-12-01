# import student
# s1=int(input("Enter marks:"))
# s3=int(input("Enter marks:"))
# s2=int(input("Enter marks:"))
# print(student.total(s1,s2,s3))
# print(student.percent())
from student import total, percent, grade

s1 = int(input("Enter subject 1 marks: "))
s2 = int(input("Enter subject 2 marks: "))
s3 = int(input("Enter subject 3 marks: "))

t = total(s1, s2, s3)
p = percent(s1, s2, s3)
g = grade(p)

print("Total Marks:", t)
print("Percentage:", p)
print("Grade:", g)