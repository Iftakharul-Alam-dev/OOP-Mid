class StudentDatabase:
    student_list=[] 
    @classmethod
    def add_student(self,student):
        self.student_list.append(student)

class Student:
    def __init__(self,student_id,name,department,is_enrolled):
        self.__student_id=student_id
        self.__name=name
        self.__department=department
        self.__is_enrolled=is_enrolled
        StudentDatabase.add_student(self)
    
    def enroll_student(self):
        if(self.__is_enrolled==False):
            self.__is_enrolled=True
            print(f'The student {self.__name} has enrolled succesfully')
        else:
            print(f'The student {self.__name} is already enrolled')
    
    def drop_student(self):
        if(self.__is_enrolled==True):
            self.__is_enrolled=False
            print(f'The student {self.__name} has dropped succesfully')
        else:
            print(f'The student {self.__name} is not enrolled')
    
    def view_student_info(self):
        print(f'Student id : {self.__student_id}')
        print(f'Name : {self.__name}')
        print(f'Department : {self.__department}')
        if(self.__is_enrolled==True):
            print(f'Enrollment Status : Enrolled')
        else:
            print(f'Enrollment Status : Not Enrolled')

opt=input("Choose a option from below")
print("1. View All Students")    
print("2. Enroll Student")    
print("3. Drop Student")    
print("4. Exit")



    