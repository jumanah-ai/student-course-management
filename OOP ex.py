class student:
    def __init__(self,name,age,grade):
        self.name=name#store the name in the object
        self.age=age
        self.grade=grade

    def get_grade(self):
     return self.grade

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age


class course:
    def __init__(self,name,max_students):
        self.name=name # why return name aging;
        ''' 
        bc its like java you need to re-constructing 
        in every constractor
         '''

        self.max_students=max_students
        self.students=[]# creat an empty list store students


    def add_student(self,student):
        if len(self.students) <  self.max_students:#Checks if the course is not full.
            self.students.append(student)#add the students to the list
            print('the student has already been added')
            return True# if the students was added


        print('the course is full')
        return False# if course is full


    def get_average_grade(self):
        value=0# creat a var to store total grade
        for student in self.students:
            value+=student.get_grade()# add student grade to value
        return value/len(self.students)#average grade


#creat an instance
s1=student('Tim',21,95)
s2=student('bill',19,75)
s3=student('jill',19,65)
s4=student('jojo',21,99)
s5=student('julia',26,90)

course=course('Ai',4)
course.add_student(s1)
course.add_student(s2)
course.add_student(s3)
course.add_student(s4)
print(course.add_student(s5))
print('the averages is',course.get_average_grade())
print('the name of s1',s1.get_name(),'the age is',s1.get_age())
