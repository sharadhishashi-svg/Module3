import math #importing math module
#using ceil and floor functiom of math module
print('The Floor and Ceiling value of 34.26 are: ' + str(math.ceil(34.26)) + ', ' + str(math.floor(34.26)))

x = 15
y = -44
#using copysign function
print('The value of x after copying the sign from y is: ' + str(math.copysign(x, y)))

#using fabs and gcd function
print('Absolute value of -123 and 78 are: ' + str(math.fabs(-123)) + ', ' + str(math.fabs(78    )))

print('The GCD of 12 and 36 : ' + str(math.gcd(12, 36)))
