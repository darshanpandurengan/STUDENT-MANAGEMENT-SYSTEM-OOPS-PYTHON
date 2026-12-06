from StudentManager import * 
from CourseManager import * 

class Application : 
    def __init__(self) :

        self.StudentManager = StudentManager() 
        self.CourseManager = CourseManager() 
    def print_menu(self) : 

        print("1. Register Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Register Course") 
        print("5. View All course") 
        print("6. Register a course to student") 
        print("7. View Student Registered Courses")
        print("8. Exit")

    def is_valid_input(self , prompt) : 
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                print("Invalid input. Please enter a whole number.")
    
    def run(self) :
        while True : 
            self.print_menu() 

            prompt = "Enter your choice : "
            choice = self.is_valid_input(prompt)

            if choice == 1 : 
                self.StudentManager.register_student() 
            elif choice == 2 : 
                self.StudentManager.display() 
            elif choice == 3 : 
                student_id = input("Enter Student ID :") 
                self.StudentManager.search_student(student_id) 
            elif choice == 4 : 
                self.CourseManager.add_course()
            elif choice == 5 : 
                self.CourseManager.display_course()
            elif choice == 6 : 
                student_id = input("Enter Student ID: ")
                course_id = input("Enter Course ID: ")
                course = self.CourseManager.get_course(course_id)
                if course is None:
                    print("Course not found!")
                else:
                    self.StudentManager.register_course_to_student(student_id, course)
            elif choice == 7 : 
                student_id = input("Enter Student ID :") 
                self.StudentManager.display_registered_course_to_student(student_id) 
            elif choice == 8 : 
                print("Exiting....") 
                break 
            else : 
                print("Invalid input ! ") 
    
