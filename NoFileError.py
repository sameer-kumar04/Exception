def openFile(filename):
    try:
        file = open(filename)

        content = file.read()

        print(f"Content : {content}")

    except FileNotFoundError:
        print("File not Found")

openFile("some.txt")