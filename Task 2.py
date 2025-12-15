
# Task 2: Write and Append Data to a File

# Step 1: Take input from the user and write to the file
user_input = input("Enter a number: ")

file = open("output.txt", "w")
file.write("User entered: " + user_input + "\n")
file.close()

# Step 2: Append additional data to the same file
file = open("output.txt", "a")
file.write("This data is appended to the file.\n")
file.close()

# Step 3: Read and display the final content of the file
file = open("output.txt", "r")
print("\nFinal content of the file:")
print(file.read())
file.close()
