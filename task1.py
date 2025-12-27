# Program to read a text file and handle FileNotFoundError

def read_file_line_by_line(filename):
    """
    Opens and reads a text file line by line, handling FileNotFoundError.
    """
    try:
        # Use 'with' statement for automatic file closing
        with open(filename, 'r') as file:
            print(f"--- Content of {filename} ---")
            for line in file:
                # 'end=""' prevents double newlines as 'print' adds its own newline character
                print(line, end="")
            print(f"\n--- End of file content ---")
    except FileNotFoundError:
        # Handle the error if the file does not exist
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        # Handle any other potential exceptions
        print(f"An unexpected error occurred: {e}")

# Specify the file name as requested
file_name = "sample.txt"

# Run the function
read_file_line_by_line(file_name)