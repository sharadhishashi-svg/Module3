#using a try and except 
try:
    num = int(input("Enter a number: "))
    print("The number entered is", num)
#using value error 
except ValueError as exception:
    print("Exception:", exception)
