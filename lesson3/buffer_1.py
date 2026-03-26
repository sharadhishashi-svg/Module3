# Buffer Activity 1: Password Check (break)

while True:
    pwd = input("Enter password: ")

    if pwd == "Codingal123":
        print("Access granted!")
        break
    else:
        print("Wrong password. Try again.")