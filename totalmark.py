#write a program to print total marks
#roll no:92400527178,name:chitra padia

m1 = int(input("Enter marks of subject 1:"))
m2 = int(input("Enter marks of subject 2:"))
m3 = int(input("Enter marks of subject 3:"))
m4 = int(input("Enter marks of subject 4:"))


total = m1 + m2 + m3 + m4
percentage = total / 4

if m1 < 40 or m2 < 40 or m3 < 40 or m4 < 40:
    result = "FAIL"
    grade = "No Grade"
else:
    result = "PASS"
    if percentage >= 75:
        grade = "A"
    elif percentage >=60:
        grade = "B"
    elif percentage >=50:
        grade = "C"
    else:
        grade = "0"
print("Total:",total)
print("percentage:",percentage)
print("Result:",result)
print("Grade:",grade)
        
    
    
