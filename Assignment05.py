#------------------------------------------------------------------------------------------ #
# Title: Assignment05
# Desc: This assignment demonstrates using dictionaries, files, and exception handling
# Change Log: (Who, When, What)
# Parth Dave, 08/13/2025, Created Script
#  ------------------------------------------------------------------------------------------ #

import json

# Constants
MENU ="""---- Course Registration Program ----
Select from the following menu: 
1. Register a Student for a Course
2. Show current data 
3. Save data to a file
4. Exit the program
-----------------------------------------"""

FILE_NAME = "Enrollments.json"

# Variables
student_first_name: str = ""
student_last_name: str = ""
course_name:str = ""
file = None
menu_choice: str = ""
student_data: dict = {}
students: list = []

# Load existing data from the JSON file
try:
    with open(FILE_NAME, 'r') as file:
        students = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    print("Error reading the file. Starting with an empty list.")

# Main program loop
while True:
    print(MENU)
    menu_choice = input("Enter your choice: ")

    if menu_choice == '1':
        # Register a Student for a Course
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.strip():
                raise ValueError("First name cannot be empty.")
            if not student_first_name.isalpha():
                raise ValueError("First name cannot contain numbers or special characters.")

            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.strip():
                raise ValueError("Last name cannot be empty.")
            if not student_last_name.isalpha():
                raise ValueError("First name cannot contain numbers or special characters.")
            course_name = input("Enter the course name: ")

            student_data = {
                "first_name": student_first_name,
                "last_name": student_last_name,
                "course": course_name
            }
            students.append(student_data)
            print(f"Registered: {student_data}")

        except ValueError as e:
            print(f"Error: {e}")

    elif menu_choice == '2':
        # Show current data
        if students:
            print("Current Registrations:")
            print("-"*50)
            for student in students:
                print(f"{student_data['first_name']}, {student_data['last_name']}, {student_data['course']}")
                print("-" * 50)
        else:
            print("No registrations found.")

    elif menu_choice == '3':
        # Save data to a file
        try:
            with open(FILE_NAME, 'w') as file:
                json.dump(students, file)
            print("Data saved to file:")
            for student in students:
                print(student)
        except Exception as e:
            print(f"Error saving to file: {e}")

    elif menu_choice == '4':
        # Exit the program
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please select a valid option.")