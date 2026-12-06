from Course import * 

class CourseManager() : 
    def __init__(self) : 
        self.Courses = [] 
    
    def add_course(self) : 
        course_id = input("Enter Course ID :")
        if self.find_course(course_id) : 
            print(f"Course with ID : {course_id} already exists!")
            return 
        course_name = input("Enter Course Name :") 
        self.Courses.append(Course(course_id , course_name))
        print("Course registered successfully!")
    
    def find_course(self , course_id) : 
        for course in self.Courses : 
            if course.course_id == course_id : 
                return True 
        return False 
    

    def get_course(self, course_id):
        for course in self.Courses:
            if course.course_id == course_id:
                return course
        return None

    
    def display_course(self) : 
        if len(self.Courses) == 0 : 
            print("Course list is empty !") 
            return   
        for course in self.Courses : 
            print(course) 