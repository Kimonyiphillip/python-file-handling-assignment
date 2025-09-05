# Error Handling Lab

filename = input("Enter the filename: ")

try:
    with open(filename, "r") as file:
        print("\nFile Content:")
        print(file.read())

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print(" Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    print("\n Program finished (with or without errors).")
