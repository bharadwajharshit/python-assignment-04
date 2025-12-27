Python Programs: File Handling and Error Management
1. Introduction

This repository contains Python programs that demonstrate file handling operations and error management. The programs focus on reading from files, writing and appending data to files, and handling file-related errors gracefully using exception handling. These tasks are essential for understanding data persistence and robust program execution in Python.

2. Objectives

The objectives of this assignment are:

To understand how to open and read text files in Python.

To learn how to write and append data to files.

To implement exception handling for file-related errors.

To display file contents in a structured and readable format.

3. Program Descriptions
3.1 Task 1: Read a File and Handle Errors
Problem Statement

Write a Python program that:

Opens and reads a text file named sample.txt.

Prints its content line by line.

Handles errors gracefully if the file does not exist.

Description

This program attempts to open and read the contents of a file named sample.txt. If the file is found, its contents are displayed line by line. If the file does not exist, the program handles the error using exception handling and displays an appropriate error message without terminating abruptly.

Sample Output
File contents:
This is line one.
This is line two.
This is line three.


If the file does not exist:

Error: sample.txt file not found.

3.2 Task 2: Write and Append Data to a File
Problem Statement

Write a Python program that:

Takes user input and writes it to a file named output.txt.

Appends additional data to the same file.

Reads and displays the final content of the file.

Description

This program first takes input from the user and writes it to a file named output.txt. It then appends additional data to the same file without overwriting the existing content. Finally, the program reads and displays the complete contents of the file to confirm successful write and append operations.

Sample Output
Enter text to write to the file: Hello World
Enter text to append to the file: This is additional data.

Final content of output.txt:
Hello World
This is additional data.

4. Technologies Used

Programming Language: Python

Python Version: Python 3.x

5. How to Execute the Programs

Ensure Python 3.x is installed on your system.

Open a terminal or command prompt.

Navigate to the directory containing the Python files.

Run the programs using the command:

python filename.py

6. Conclusion

These programs successfully demonstrate file handling techniques in Python, including reading, writing, appending, and error handling. They provide practical exposure to managing files safely and efficiently, which is a critical skill in real-world programming applications.