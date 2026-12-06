# Student Management System (Python OOP)

A menu-driven Student Management System developed using **Python and Object-Oriented Programming (OOP)**. This project allows users to manage student records, courses, and student-course registrations through a simple command-line interface.

## Features

### Student Management
- Register new students.
- Prevent duplicate student IDs.
- View all registered students.
- Search for a student using their ID.
- View courses registered by a student.

### Course Management
- Add new courses.
- Prevent duplicate course IDs.
- View all available courses.
- Register courses to students.
- Prevent a student from registering for the same course more than once.

### Input Validation
- Handles invalid menu inputs.
- Displays appropriate messages when students or courses are not found.
- Provides a simple menu-driven interface.

## Project Structure

```text
STUDENT-MANAGEMENT-SYSTEM-OOPS-PYTHON/
│
├── Student.py
├── StudentManager.py
│
├── Course.py
├── CourseManager.py
│
├── application.py
├── main.py
│
└── README.md
```

## Technologies Used

- **Programming Language:** Python
- **Concepts:** Object-Oriented Programming (OOP)
- **Data Structures:** Python Lists
- **Interface:** Command-Line Interface (CLI)

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/darshanpandurengan/STUDENT-MANAGEMENT-SYSTEM-OOPS-PYTHON.git
```

### 2. Navigate to the Project Directory

```bash
cd STUDENT-MANAGEMENT-SYSTEM-OOPS-PYTHON
```

### 3. Run the Application

```bash
python main.py
```

No external Python packages are required.

## Application Menu

```text

1. Register Student
2. View All Students
3. Search Student
4. Register Course
5. View All Courses
6. Register a Course to Student
7. View Student Registered Courses
8. Exit

Enter your choice:
```

## OOP Concepts Used

This project demonstrates the following Object-Oriented Programming concepts:

- **Classes and Objects:** Separate classes represent students, courses, and managers.
- **Constructors:** Initialize objects with their required attributes.
- **Encapsulation:** Organize related data and operations within classes.
- **Methods:** Implement student and course management operations.
- **Object Relationships:** Associate course objects with student objects.

## Data Storage

The current version stores student and course information in Python lists while the application is running.

**Note:** Data is not permanently stored. Records are lost when the application is closed.


## Author

**Darshan P**

GitHub: [@darshanpandurengan](https://github.com/darshanpandurengan)

**Repository:** [Student Management System – OOP Python](https://github.com/darshanpandurengan/STUDENT-MANAGEMENT-SYSTEM-OOPS-PYTHON)

---

If you find this project useful, consider giving the repository a ⭐ on GitHub!
