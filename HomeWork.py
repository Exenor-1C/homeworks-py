class Mentor():
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Student():
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []
        self.grades = {}
        self.finished_courses = []


    def __str__(self):
        return f' Имя: {self.name} \n Фамилия: {self.surname}\n \
        Средняя оценка за домашние задания: {self.Averate_grades()}\n \
        Курсы в процессе обучения: {", ".join(self.courses_in_progress)}\n \
        Завершенные курсы: {", ".join(self.finished_courses)}'
    
    def rate_lecture(self, lecturer, courses, grade):
        if isinstance(lecturer, Lecturer)\
            and courses in self.courses_in_progress\
            and courses in lecturer.courses_attached\
            and 0 <= grade <= 10:

            if courses in lecturer.grades:
                lecturer.grades[courses] += [grade]
            else:
                lecturer.grades[courses] = [grade]
        else:
            return 'ERROR'

    def Averate_grades(self):
        A_grades = 0
        if len(self.grades) == 0:
            return A_grades
        
        for grade in self.grades.values():
            A_grades += grade
        return A_grades / len(self.grades)

        

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def __str__(self):
         return f'{self.name} {self.surname} средняя оценка за лекции {self.Averate_grades()}'

    def Averate_grades(self):
        if len(self.grades) == 0:
            return 0
        
        A_grades = 0
        for grade in self.grades.values():
            A_grades += grade

        return A_grades / len(self.grades)

    
class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f'{self.name} {self.surname}'


    def rate_hw(self, student, course, grade):
        if isinstance(student, Student)\
            and course in self.courses_attached\
            and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'ERROR'
        
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Петр', 'Петров')
print(isinstance(lecturer, Mentor))
print(isinstance(reviewer, Mentor))
print(lecturer.courses_attached)
print(reviewer.courses_attached)

student = Student('Ольга','Алехина','Ж')
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')
 
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']
 
print(student.rate_lecture(lecturer, 'Python', 7))   # None
print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка
 
print(lecturer.grades)  # {'Python': [7]} 
print(student)