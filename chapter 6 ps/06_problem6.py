markS =int(input("Enter your marks:"))
if (markS<=100 and markS>=90):
    grade = "Ex"
elif (markS<90 and markS>=80):
    grade = "A"
elif (markS<80 and markS>=70):
    grade = "B"
elif (markS<70 and markS>=60):
    grade = "C"
elif (markS<60 and markS>=50):
    grade = "D"
elif (markS<50):
    grade = "F"
print("Your grade is:", grade)