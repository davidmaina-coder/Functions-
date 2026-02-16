#python functions
import math
radius = int(input("enter radius"))
height = int(input("enter height"))

def volume(radius,height):
    volume = math.pi*math.pow(radius,2)*height
    return volume
print(volume(radius,height))




def grading_system(marks):
    print(input("Enter marks"))
    if marks >= 90:
        print("Grade: A")
    elif marks >= 80:
        print("Grade: B")
    elif marks >= 70:
        print("Grade: C")
    elif marks >= 60:
        print("Grade: D")
    else:
        print("Grade: F")


