def greet():
    print("hello i am chat bot my name is SmartAi")
    print("i was created in 2026")

def your_name():
    print("what is your good name ?")
    name= input()

    print("daymmm thats wonderfull name bro")
    print(f'nice to see you {name}')

    

def math():
    print("i will do some math calculation for U")
    print("just give me the two numbers andd tell me what you need to perfrom")
    a=int(input())
    b=int(input())

    print("choose which operation you want to perform")
    print("1.addition")
    print("2. sub")
    print("3. div")
    print("4. mult")
    print("4. end")


    while True:
        choice = int(input("Enter your choice: "))

        if (choice ==1):
            add = a+b
            print("this is addtion", add) 

        elif (choice ==2):
            sub = a-b
            print("this is sub", sub)

        elif (choice ==3):
            div = a/b
            print("this is div", div)

        elif (choice ==4):
            mul = a*b
            print("this is mult", mul)
        
        elif (choice ==5):
            print("thank you")
            break

        else:
            print("Invalid choice. Please try again.")


def test():
    print("Let's test your programming knowledge.")
    print("Why do we use methods?")
    print("1. To repeat a statement multiple times.")
    print("2. To decompose a program into several small subroutines.")
    print("3. To determine the execution time of a program.")
    print("4. To interrupt the execution of a program.")

    answer = 2
    guess = int(input())

    while guess != answer:
        print("Please, try again.")
        guess = int(input())

    print('Completed, have a nice day!')

            


greet()
your_name()
math()
test()

