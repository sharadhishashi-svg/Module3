import random
#importing module
running= True #initialise
num = str(random.randint(0,9)) #random in-built function
 
print("I will generate a number from 0 to 9, \nand you have to guess the number one digit at a time.")
print("The game ends when you get 1 point!")
#iterate loop till the condition is true    
while running:
  guess = input("Give me your best guess! \n")
  if num == guess:
    print("You win the game")
    print("The number was",num)
    break 
    
  else:
    print("Your guess isn't quite right, try again. \n")