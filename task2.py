# Program to write, append, and read data to a file

def write_and_append_to_file(filename):
    """
    Takes user input to write to a file, appends additional data, 
    and then reads the file's final content.
    """
    try:
        # 1. Take user input and write to the file (using 'w' mode for writing/creating)
        user_input = input("Enter content to write to the file initially: ")
        with open(filename, 'w') as file:
            file.write(user_input + "\n")
        print(f"Successfully wrote initial data to '{filename}'.")

        # 2. Append additional data to the same file (using 'a' mode for appending)
        additional_data = input("Enter additional content to append: ")
        with open(filename, 'a') as file:
            file.write(additional_data + "\n")
        print(f"Successfully appended additional data to '{filename}'.")

        # 3. Read and display the final content of the file (using 'r' mode for reading)
        print(f"\n--- Final content of '{filename}' ---")
        with open(filename, 'r') as file:
            content = file.read()
            print(content, end="")
        print(f"--- End of file content ---")

    except IOError as e:
        print(f"An I/O error occurred: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Specify the file name as requested
file_name = "output.txt"

# Run the function
write_and_append_to_file(file_name)