def divide_numbers(a,b):
    try:
        result = a / b
        print(result)
    except ZeroDivisionError:
        print("Cannot Divide By Zero")


num1 = int(input("Enter First Number : "))
num2 = int(input("Enter Secound Number : "))

divide_numbers(num1,num2)