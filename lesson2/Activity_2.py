#define function to calculate cube
def cube(num):
  return num**3
  
#define a function which will execute cube function if the user entered number is divisible by 3
def div_by_three(num):
  if num %3 ==0:
    return cube(num)
  else:
    return False
#display result
print(div_by_three(16))
print(div_by_three(3))