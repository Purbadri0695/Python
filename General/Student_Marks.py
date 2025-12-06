marks1 = int(input("Enter your marks: "))
marks2 = int(input("Enter your marks: "))
marks3 = int(input("Enter your marks: "))

total_percentage = (100*(marks1+ marks2 + marks3))/300

if(total_percentage >= 40 and marks1 >= 33 and marks2 >= 33 and marks3 >= 33):
    print("You have passed:", total_percentage)

else:
    print("You have failed, try again next year:", total_percentage)