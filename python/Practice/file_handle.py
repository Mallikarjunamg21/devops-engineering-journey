#write in file by creating a new file
with open("student_notes.txt", "w") as file:
    file.write("I am learning Python file handling.\n")
    file.write("This text was written by my Python program.\n")
print("File written successfully.")

#read from file which is already created
with open("student_notes.txt", "r") as file:
    content = file.read()
    print("File content:")
    print(content)
    print("File read successfully.")
    
