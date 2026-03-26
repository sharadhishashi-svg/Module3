# Define a function called hotel_cost with one argument nights as input.
def hotel_cost(nights):
    return 300*nights

#Define a function called plane_ride_cost that takes a string, city, as input.
def plane_ride_cost(city):
    if "New Delhi" == city:
        return 5000
    elif "Mumbai" == city:
        return 2500
    elif "Hydrabad" == city:
        return 2300
    elif "Chennai" == city:
        return 4750

#Define a function called rental_car_cost with an argument called days    
def rental_car_cost(days):
    if days>=7 :
        return 40*days - 150
    elif days>=3 :
        return 40*days - 120
    else:
        return 40*days
        
#Define a function called trip cost with argument day, money and city
def trip_cost(city, days, spending_money):
    return rental_car_cost(days) + hotel_cost(days) + plane_ride_cost(city) + spending_money
	
print("Cost of car rental: ",rental_car_cost(4))

print("Cost of plane ride: ",plane_ride_cost("Chennai"))

print("Cost of hotel room: ", hotel_cost(3))

print("Total cost of the trip:",trip_cost("Chennai",3,10000))

print(trip_cost("Mumbai",2,15000))