def get_int_input():
    try:
        value = int(input("Enter Any Number : "))
        print(value)

    except ValueError:
        print("Entered Value is not Integer")

get_int_input()
