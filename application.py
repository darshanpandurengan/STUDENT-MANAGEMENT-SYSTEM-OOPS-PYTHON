from StudentManager import * 

class application : 
    def __init__(self) :

        self.StudentManager = StudentManager() 
    
    def print_menu(self) : 

        print("1. Register Student")
        print("2. View All Students")
        print("3. Search Student") 
        print("4. Exit") 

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
                print("Exiting....") 
                break 
            else : 
                print("Invalid input ! ") 
    