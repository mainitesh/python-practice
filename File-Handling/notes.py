note = input("Enter your note: ")
with open("notes.txt", "a") as file:
    file.write(note + "\n")
with open("notes.txt", "r") as file:
    print(file.read())
