import os

# Specify the path of the directory you want to list
directory_path = '/Windows'  # Current directory, change as needed

try:
    # Get the list of all files and directories
    contents = os.listdir(directory_path)
    
    print(f"Contents of '{directory_path}':")
    for item in contents:
        print(item)

except FileNotFoundError:
    print("The specified directory does not exist.")
except PermissionError:
    print("You do not have the necessary permissions to access this directory.")
