# Student Grade Calculater

def calculate_garde(average):
    if average >= 90:
      return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
marks1=float(input("enter marks of subject 1: "))
marks2=float(input("enter marks of subject 2: "))
marks3=float(input("enter marks of subject 3: "))

average=(marks1 + marks2 + marks3) / 3
grade=calculate_garde(average)

print("Average grade is ",average)
print("Grade is ",grade)