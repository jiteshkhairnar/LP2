def help_desk():
    print("\n choose the problem in your systum")
    print("1. network problem")
    print("2. display issue")
    print("3. login error")
    print("4 end")

    print("----------------help desk--------------")

while True:
    help_desk()
    choice = int(input("Enter ypur choice"))
    if (choice==1):
        print("solution: check the cable correctly")
        break

    elif(choice==2):
        print("solution: check the brighness level")
        break

    elif(choice==3):
        print("solution: check the ID and PASS")
        break

    elif(choice==4):
        print("thank you have a great day")
        break

    else:
        print("invalid selction")

help_desk()