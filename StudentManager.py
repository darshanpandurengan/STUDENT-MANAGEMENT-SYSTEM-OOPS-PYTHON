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
    
    def get_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None
    
    def register_course_to_student(self , student_id , course) : 
        student = self.get_student(student_id) 
        if student is None : 
            print("Student not found !") 
            return  
        for registered in student.registered_course : 
            if registered.course_id == course.course_id : 
                print("This course already registered !") 
                return  
        student.registered_course.append(course)
        print("Course registered to student") 
    
    def display_registered_course_to_student(self , student_id) : 
        student = self.get_student(student_id) 

        if student is None : 
            print(f"No student with ID : {student_id} is present") 
            return 
        if len(student.registered_course) == 0 : 
            print("No course registered to the student") 
            return 
        for course in student.registered_course : 
            print(course)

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
    
