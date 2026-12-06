class Student : 

    def __init__(self , student_id , student_name) : 
        self.student_id = student_id 
        self.student_name = student_name
        self.registered_course = [] 
       
    def __str__(self) : 
        return f"Student Name : {self.student_name} | Student ID : {self.student_id}"
