# Import the regular expressions module for pattern matching (email validation)
import re   

# Import the operating system module for file path operations and file existence checks
import os   

# Import email utilities for better email validation
from email.utils import parseaddr

# Constants for file paths (addressing comment #2)
STUDENTS_FILE = "students.txt"
REPORT_FILE = "report.txt"

# OOP: Student Class

# Define a class called Student to represent individual student objects
class Student:
    # Docstring explaining what this class does
    """A class to represent a student with name, marks, and email."""

    # Constructor method that runs when creating a new Student object
    def __init__(self, name, marks, email):
        # Store the student's name as an instance variable
        self.name = name                     
        # Convert marks from string to integer and store it
        self.marks = int(marks)              
        # Store the student's email address
        self.email = email                   

    # Method to check if student has passing marks (returns True/False)
    def is_passed(self) -> bool:
        # Docstring explaining what this method does
        """Check if the student passed (40 or more marks)."""
        # Return True if marks are 40 or above, False otherwise
        return self.marks >= 40

    # Method to calculate and return the student's letter grade
    def grade(self) -> str:
        # Docstring explaining what this method returns
        """Return a grade based on marks."""
        # Check if marks are 90 or above for grade A
        if self.marks >= 90:
            return "A"   # Return A for excellent performance
        # Check if marks are 75 or above for grade B
        elif self.marks >= 75:
            return "B"   # Return B for good performance
        # Check if marks are 50 or above for grade C
        elif self.marks >= 50:
            return "C"   # Return C for average performance
        # If marks are below 50, assign grade F
        else:
            return "F"   # Return F for failing performance

    # Special method that defines how Student objects are displayed when printed
    def __str__(self):
        # Docstring explaining the purpose of this method
        """Formatted student info when printed."""
        # Return formatted string with name, marks, email, and calculated grade
        return f"{self.name} ({self.marks}) - {self.email} | Grade: {self.grade()}"
    
    # Special method for debugging and logging (addressing comment #3)
    def __repr__(self):
        # Docstring explaining the purpose of this method
        """Unambiguous representation of Student object for debugging."""
        # Return string that could recreate the object
        return f"Student('{self.name}', {self.marks}, '{self.email}')"

# Regex Utils

# Function to validate email addresses using more strict regex (addressing comment #1)
def is_valid_email(email: str) -> bool:
    # Docstring explaining what this function does
    """Check if an email address is valid using strict regex and email utils."""
    # First try using built-in email parser for safer validation
    try:
        parsed_name, parsed_email = parseaddr(email)
        if not parsed_email or '@' not in parsed_email:
            return False
    except:
        return False
    
    # More strict regex pattern that prevents issues like abc@.com
    # Ensures domain has at least one character before and after the dot
    pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9._-]*[a-zA-Z0-9])?@[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])?\.[a-zA-Z]{2,}$'   
    # Use re.match to check if email matches pattern, return True if match found
    return re.match(pattern, email) is not None

# Functional Programming Utils

# Function that filters students to keep only those with valid email addresses
def filter_valid_emails(students):
    # Docstring explaining the function's purpose
    """Return only students with valid emails."""
    # Use filter() with lambda to keep students whose emails are valid
    # Convert filter object to list and return it
    return list(filter(lambda s: is_valid_email(s.email), students))

# Function that extracts just the names from a list of student objects
def map_to_names(students):
    # Docstring explaining what this function returns
    """Return only the names of students."""
    # Use map() with lambda to extract name attribute from each student
    # Convert map object to list and return it
    return list(map(lambda s: s.name, students))

# Function to calculate the average marks of all students in the list
def average_marks(students):
    # Docstring explaining the calculation performed
    """Return the average marks of all students."""
    # Check if the students list is empty
    if not students:   
        # Return 0 if no students to avoid division by zero
        return 0
    # Use map() to extract marks, then sum() to add them all
    total = sum(map(lambda s: s.marks, students))  
    # Divide total marks by number of students to get average
    return total / len(students)                   

# Function to get the top N students based on their marks
def top_students(students, n=3):
    # Docstring explaining the function with default parameter
    """Return the top N students based on marks."""
    # Sort students by marks in descending order, then take first n students
    # sorted() creates new list, key= tells it to sort by marks, reverse=True for highest first
    return sorted(students, key=lambda s: s.marks, reverse=True)[:n]

# File Handling

# Helper function to print file path (addressing comment #4)
def print_file_saved(file_path, action="saved"):
    """Helper function to print where file was saved with full path."""
    print(f"File {action} to: {os.path.abspath(file_path)}")

# Function to read student data from a text file
def read_students(file_path):
    # Docstring explaining what this function reads and returns
    """Read student records from a file and return as a list of strings."""
    # Check if the file exists at the given path
    if not os.path.exists(file_path):   
        # If file doesn't exist, return empty list instead of crashing
        return []
    # Open file in read mode using 'with' statement for automatic closing
    with open(file_path, "r") as f:
        # Read all lines, strip whitespace, and keep only non-empty lines
        return [line.strip() for line in f.readlines() if line.strip()]

# Function to save student data to a text file
def write_students(file_path, students):
    # Docstring explaining the file format used
    """Write all student records to a file in name,marks,email format."""
    # Open file in write mode (overwrites existing content)
    with open(file_path, "w") as f:
        # Loop through each student object in the list
        for s in students:
            # Write student data in CSV format: name,marks,email
            f.write(f"{s.name},{s.marks},{s.email}\n")

# Function to save generated report text to a file
def write_report(file_path, data):
    # Docstring explaining what gets written to file
    """Write the generated report into a text file."""
    # Open file in write mode
    with open(file_path, "w") as f:
        # Write the entire data string to the file
        f.write(data)

# Reports

# Function to create a comprehensive formatted report about students
def generate_report(students):
    # Docstring explaining what kind of report is generated
    """Generate a formatted student report."""
    # Get only students with valid email addresses
    valid_students = filter_valid_emails(students)     
    # Extract just the names from valid students
    names = map_to_names(valid_students)               
    # Calculate average marks for valid students
    avg = average_marks(valid_students)                
    # Get top 3 students by marks
    top3 = top_students(valid_students, 3)             

    # Start building the report string with a header
    report = "=== Student Report ===\n\n"

    # Add section showing all valid students
    report += "All Valid Students:\n"
    # Add a line of dashes for visual separation
    report += "-" * 40 + "\n"
    # Loop through each valid student
    for s in valid_students:
        # Check if student passed and create status text
        status = "Passed" if s.is_passed() else "Failed"
        # Add student info with pass/fail status to report
        report += f"{s} | {status}\n"

    # Add average marks section with 2 decimal places
    report += "\nAverage Marks: {:.2f}\n".format(avg)

    # Add top students section
    report += "\nTop 3 Students:\n"
    # Loop through top 3 with numbered ranking
    for idx, s in enumerate(top3, start=1):
        # Add rank number, name, and marks
        report += f"{idx}. {s.name} ({s.marks})\n"

    # Add section with just student names separated by commas
    report += "\nNames Only: " + ", ".join(names) + "\n"

    # Return the complete formatted report string
    return report


# Interactive Menu

# Main function that provides interactive menu for the program
def menu():
    # Docstring explaining this is the main interface
    """Main menu for the student management system."""
    # Initialize empty list to store Student objects
    students = []

    # Try to load existing student data from file at program start (using constant)
    lines = read_students(STUDENTS_FILE)
    # Show user where we're looking for the file (full path) using helper
    print("Loading students from:", os.path.abspath(STUDENTS_FILE))

    # Process each line from the file
    for line in lines:
        # Use try-except to handle malformed lines gracefully
        try:
            # Split line by commas to get name, marks, email
            name, marks, email = line.split(",")
            # Create Student object and add to list, stripping whitespace
            students.append(Student(name.strip(), marks.strip(), email.strip()))
        # If line doesn't have exactly 3 comma-separated values
        except ValueError:
            # Show error message but continue processing other lines
            print(f"Skipping invalid line: {line}")

    # Main program loop - keep running until user chooses to exit
    while True:
        # Display the main menu options
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Show Report")
        print("3. Save Report to File")
        print("4. Save Students to File")
        print("5. Exit")

        # Get user's menu choice and remove extra whitespace
        choice = input("Enter your choice: ").strip()

        # Handle option 1: Add new student
        if choice == "1":
            # Get student name from user
            name = input("Enter name: ").strip()
            # Get student marks from user
            marks = input("Enter marks: ").strip()
            # Get student email from user
            email = input("Enter email: ").strip()
            # Try to create student object (marks conversion might fail)
            try:
                # Create new Student object with user input
                student = Student(name, marks, email)
                # Add the new student to our list
                students.append(student)
                # Confirm successful addition
                print("Student added successfully!")
            # If marks cannot be converted to integer
            except ValueError:
                # Show error message without crashing
                print("Invalid marks. Please enter a number.")

        # Handle option 2: Display report on screen
        elif choice == "2":
            # Generate the formatted report
            report = generate_report(students)
            # Display report with extra newline for readability
            print("\n" + report)

        # Handle option 3: Save report to file (using constants and helper)
        elif choice == "3":
            # Generate the formatted report
            report = generate_report(students)
            # Write report to file
            write_report(REPORT_FILE, report)
            # Show user where the file was saved using helper function
            print_file_saved(REPORT_FILE, "saved")

        # Handle option 4: Save student data to file (using constants and helper)
        elif choice == "4":
            # Write all students to the data file
            write_students(STUDENTS_FILE, students)
            # Show user where the file was saved using helper function
            print_file_saved(STUDENTS_FILE, "saved")

        # Handle option 5: Exit program
        elif choice == "5":
            # Display goodbye message
            print("Exiting Student Management System.")
            # Break out of the while loop to end program
            break

        # Handle invalid menu choices
        else:
            # Show error message and continue loop
            print("Invalid choice. Try again.")

# Program Entry

# Check if this file is being run directly (not imported as a module)
if __name__ == "__main__":
    # Start the menu system
    menu()
