from datetime import date , time , datetime
  
# calling the today
# function of date class
today_date = date.today()
now_time = datetime.now()  
print("Today's date is", today_date)
print("\nCurrent Date and time is ", now_time)

  
# Printing date's components
print("\nDate components", today_date.year, today_date.month, today_date.day)