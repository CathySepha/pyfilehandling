def read_and_modify_file():
    # Ask the user for the input filename
    filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Save modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as f:
            f.write(modified_content)

        print(f"✅ File has been modified and saved as {new_filename}")

    except FileNotFoundError:
        # If the file doesn't exist
        print("❌ Error: The file you entered does not exist. Please check the filename.")
    except PermissionError:
        # If you don't have permission to open the file
        print("❌ Error: You don't have permission to read this file.")
    except Exception as e:
        # Any other unexpected error
        print(f"❌ An unexpected error occurred: {e}")


# Run the program
read_and_modify_file()
