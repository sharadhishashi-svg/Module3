try:
    num_1, num_2 = eval(input("Enter two numbers, separated by a comma : "))
    result = num_1 / num_2
    print("Result is", result)
#using multiple except block for different type of error

except ZeroDivisionError:
    print("Division by zero is error !!, Cannot divide the number by zero")

except SyntaxError:
    print("Comma is missing. Enter numbers separated by comma like this 1, 2")

except:
    print("Wrong input")

else:
    print("No exceptions occured")

finally:
    print("This will execute no matter what")
