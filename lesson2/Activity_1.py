def calculate_amount(bill_amount,tip_percentage):
#define function to calculate the tip on bill
  amt = bill_amount*(1 + 0.01*tip_percentage)
  amt = round(amt,2)
  print(f"Please pay ${amt}")

# specify only bill_amount
# default value of tip percentage is used

calculate_amount(150,20)