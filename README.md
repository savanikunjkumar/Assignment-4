

##  Task 1: Read a File and Handle Errors

### 🔹 Problem Statement

Write a Python program that:

* Opens and reads a text file named `sample.txt`.
* Prints the file content line by line.
* Handles errors gracefully if the file does not exist.

### 🔹 Explanation

The program attempts to open the file using a `try-except` block. If the file exists, its content is read and printed line by line. If the file is missing, a friendly error message is displayed instead of crashing the program.

### 🔹 Sample Output

```
Reading file content:
This is line one
This is line two
```

If the file does not exist:

```
Error: The file 'sample.txt' does not exist.
```

---

## Task 2: Write and Append Data to a File

### 🔹 Problem Statement

Write a Python program that:

* Takes user input and writes it to a file named `output.txt`.
* Appends additional data to the same file.
* Reads and displays the final content of the file.

### 🔹 Explanation

The program first writes user input to a file using write mode. It then appends extra text using append mode. Finally, the file is opened in read mode to display the complete content.

### 🔹 Sample Output

```
Enter a number: 25

Final content of the file:
User entered: 25
This data is appended to the file.
```

---

## 🛠 Technologies Used

* Python 3

---

## ▶ How to Run the Programs

1. Ensure Python is installed on your system.
2. Clone or download this repository.
3. Open the terminal or command prompt.
4. Run the Python files using:

   ```
   python Task 2.py
   ```

---

