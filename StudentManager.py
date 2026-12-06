from Student import * 


class StudentManager : 

    def __init__(self) :
        self.students = [] 
    
    def register_student(self) : 
        student_id = input("Enter Student ID :")
        if self.find_student(student_id) : 
            print(f"Student with ID : {student_id} already exists!")
            return 
        student_name = input("Enter Student Name :") 
        self.students.append(Student(student_id , student_name ))
        print("Student registered successfully!")
    
    def find_student(self , student_id) : 
        for student in self.students : 
            if student.student_id == student_id : 
                return True 
        return False 
    
    def display(self) : 
        if len(self.students) == 0 : 
            print("Student list is empty!") 
            return 
        for student in self.students : 
            print(student) 
     
    def search_student(self , student_id) : 
        for student in self.students : 
            if student.student_id == student_id : 
                print(student) 
                return 
        print(f"No student found with ID : {student_id}")
    
