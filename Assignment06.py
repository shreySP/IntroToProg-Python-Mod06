# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#  Shreya Prakash ,08/20/2025,Created Script
# ------------------------------------------------------------------------------------------ #
import json


# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
# FILE_NAME: str = "Enrollments.csv"
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables and constants

students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.


class IO:

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):

        print(message)
        if error is not None:
            print("--Error details below --")
            print(error.__doc__)

    @staticmethod
    def output_menu(menu: str):

        print(menu)

    @staticmethod
    def input_menu_choice() -> str:

        return input("What would you like to do: ").strip()

    @staticmethod
    def output_student_courses(student_data: list):

        print("-" * 50)
        if not student_data:
            print("No registration found. ")
        else:
            for row in student_data:
                print(f'{row["FirstName"]}, {row["LastName"]}, {row["CourseName"]}')
        print("-" * 50)

    @staticmethod
    def input_student_data(student_data: list):

        # First Name
        first = input("Enter the student's first name: ").strip()
        if not first or not first.replace("-", "").replace("'", "").isalpha():
            # Allow hyphens/apostrophes as many real names include them
            raise ValueError("First name must contain only letters (hyphens/apostrophes allowed).")

        # Last Name
        last = input("Enter the student's last name: ").strip()
        if not last or not last.replace("-", "").replace("'", "").isalpha():
            raise ValueError("Last name must contain only letters (hyphens/apostrophes allowed).")

        # Course Name
        course = input("Please enter the name of the course: ").strip()


        row = {"FirstName": first, "LastName": last, "CourseName": course}
        student_data.append(row)
        print(f"You have registered {first} {last} for {course}.")



class FileProcessor:

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        file = None
        try:
            file = open(file_name, "r")
            data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("JSON root is not a list.")
            student_data.clear()
            for item in data:
                if {"FirstName", "LastName", "CourseName"} <= set(item.keys()):
                    student_data.append(
                        {"FirstName": item["FirstName"], "LastName": item["LastName"], "CourseName": item["CourseName"]}
                    )
        except FileNotFoundError as e:
            IO.output_error_messages("Note: No existing data file found. Starting with an empty list.", e)
            student_data.clear()
        except json.JSONDecodeError as e:
            IO.output_error_messages("Error: The data file is not valid JSON. Starting with an empty list.", e)
            student_data.clear()
        except Exception as e:
            IO.output_error_messages("Error: There was a problem reading the file.", e)
            student_data.clear()
        finally:
            if file is not None and not file.closed:
                file.close()

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        file = None
        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=2)
            print("The following data was saved to file!")
            IO.output_student_courses(student_data)
        except Exception as e:
            IO.output_error_messages(
                "Error: There was a problem writing to the file. Please make sure it is not open elsewhere.", e
            )
        finally:
            if file is not None and not file.closed:
                file.close()


FileProcessor.read_data_from_file(FILE_NAME, students)

while True:
    IO.output_menu(MENU)
    menu_choice = IO.input_menu_choice()

    if menu_choice == "1":
        try:
            IO.input_student_data(students)
        except ValueError as e:
            IO.output_error_messages("Input Error: Please re-enter the name(s) correctly.", e)
        except Exception as e:
            IO.output_error_messages("Error: There was a problem with your entered data.", e)

    elif menu_choice == "2":
        IO.output_student_courses(students)

    elif menu_choice == "3":
        FileProcessor.write_data_to_file(FILE_NAME, students)

    elif menu_choice == "4":
        break

    else:
        print("Please only choose option 1, 2, 3, or 4.")

print("Program Ended")
