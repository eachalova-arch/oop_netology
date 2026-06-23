def avarenge_score(grades: list[float]| dict) -> float:
    score_list = list()
        
    if isinstance(grades, dict):
        for grades_list in grades.values():
            score_list += grades_list
    else:
        score_list += grades

    if len(score_list) == 0:
        return 0
    
    if all(isinstance(x, (int, float)) for x in score_list):     
        return sum(score_list)/len(score_list)
    else:
        return sum(x for x in score_list if isinstance(x, (int, float)))/len(score_list)


class Student:

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def __str__(self):
        avr_score = avarenge_score(self.grades)

        return f"Имя: {self.name}\n\
Фамилия: {self.surname}\n\
Средняя оценка за домашние задания: {round(avr_score, 1)}\n\
Курсы в процессе изучения: {", ".join(self.courses_in_progress)} \n\
Завершенные курсы: {", ".join(self.finished_courses)}"

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

class Mentor:

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
    
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and isinstance(self, Reviewer) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        avr_score = avarenge_score(self.grades)

        return f"Имя: {self.name}\n\
Фамилия: {self.surname}\n\
Средняя оценка за лекции: {round(avr_score, 1)}"

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f"Имя: {self.name}\n\
Фамилия: {self.surname}"

def comparing_person(person: Student | Lecturer) -> float:
    return avarenge_score(person.grades)


def avarenge_students_score(students, course) -> float:
    grades = list()
    for student in students:
        if isinstance(student, Student):
            grades += student.grades.get(course)
    return avarenge_score(grades)

def avarenge_lecturers_score(lecturers, course) -> float:
    grades = list()
    for lecturer in lecturers:
        if isinstance(lecturer, Lecturer):
            grades += lecturer.grades.get(course)
    return avarenge_score(grades)


best_student = Student('Rouy', 'Eman', 'your_gender')
best_student.finished_courses += ['Git']
best_student.courses_in_progress += ['Python']
best_student.grades['Git'] = [10, 10, 10, 10, 10]
best_student.grades['Python'] = [10, 10]

print(best_student.finished_courses)
print(best_student.courses_in_progress)
print(best_student.grades)

cool_mentor = Mentor('some', 'Buddy')
cool_mentor.courses_attached += ['Python']
print(cool_mentor.courses_attached)
cool_mentor.rate_hw(best_student, 'Python', 10)
print(best_student.grades)

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []

student = Student('Алёхина', 'Ольга', 'Ж')
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']
 
print(student.rate_lecture(lecturer, 'Python', 7))   # None
print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка
 
print(lecturer.grades)  # {'Python': [7]}  

some_reviewer = Reviewer('Some', 'Buddy')
print(some_reviewer)

some_lecturer = Lecturer('Some', 'Buddy')
some_lecturer.courses_attached += ['Python', 'Git']
some_lecturer.grades['Git'] = [10, 10, 9, 10, 10]
some_lecturer.grades['Python'] = [10, 10]
print(some_lecturer)

some_student = Student('Ruoy', 'Eman', 'Ж')
some_student.courses_in_progress += ['Python', 'Git']
some_student.finished_courses += ['Введение в программирование']
some_student.grades['Git'] = [10, 10, 9, 10, 10]
some_student.grades['Python'] = [10, 10]
print(some_student)

if comparing_person(best_student) == comparing_person(some_student):
    print("It is the best student")
elif comparing_person(best_student) > comparing_person(some_student):
    print("It is not the best student")
elif comparing_person(best_student) < comparing_person(some_student):
    print("best_student is not the best student")    

print(avarenge_students_score([best_student, some_student], 'Python'))
print(avarenge_lecturers_score([lecturer, some_lecturer], 'Python'))
