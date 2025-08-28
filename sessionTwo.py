file = open("purityToDoList.pdf","w")
file.write("This is a to do list for purity.\n")
file.write("1. Write code.\n")

# Read the file
file = open("purityToDoList.pdf","r")   
content = file.readlines()
print(content)

# Append to the file
file = open("purityToDoList.pdf","a")
file.write("2. Test code.\n")
file.write("3. Debug code.\n")

#Error Handling Example

try:
    file = open('non_existent_file.txt', 'r')
    content = file.read()
    print(content)
except FileNotFoundError:
    print("Error: The file was not found.")



