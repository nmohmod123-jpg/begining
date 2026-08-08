print ("welcome to the grade calculator")
grade = float(input("Enter your grade: "))
if grade >= 90:
    print("You got an A!")
elif grade >= 80:
    print("You got a B!")
else:
    print("You got a C or lower.")