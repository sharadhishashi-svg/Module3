def add(x, y):    
   # This function is used for adding two numbers   
   return x + y   
def subtract(x, y):   
   # This function is used for subtracting two numbers  
   return x - y   
def multiply(x, y):   
   # This function is used for multiplying two numbers  
   return x * y   
def divide(x, y):   
   # This function is used for dividing two numbers    
   return x / y 
      
# Now we will take inputs from the user    
print ("Please select the operation.")    
print ("1. Add")    
print ("2. Subtract")    
print ("3. Multiply")    
print ("4. Divide")    
    
choice = int(input("Please enter choice (1/ 2/ 3/ 4): "))    
    
num1 = int (input ("Please enter the first number: "))    
num2 = int (input ("Please enter the second number: "))    
    
if choice == 1:    
   print (num1, " + ", num2, " = ", add(num1, num2))    
    
elif choice == 2:    
   print (num1, " - ", num2, " = ", subtract(num1, num2))    
    
elif choice == 3:    
   print (num1, " * ", num2, " = ", multiply(num1, num2))  

elif choice == 4:    
   print (num1, " / ", num2, " = ", divide(num1, num2))    
else:    
   print ("This is an invalid input")    