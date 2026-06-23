def avarenge_score(grades: list[float]) -> float:

    if all(isinstance(x, (int, float)) for x in grades): 
        return sum(grades)/len(grades)
    else:
        return sum(x for x in grades if isinstance(x, (int, float)))/len(grades)


class Student:

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def __str__(self):
        avr_score = 0
        score_list = list()
        for grades in self.grades.values():
            score_list += grades
        avr_score = avarenge_score(score_list)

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
        avr_score = 0
        score_list = list()
        for grades in self.grades.values():
            score_list += grades
        avr_score = avarenge_score(score_list)

        return f"Имя: {self.name}\n\
Фамилия: {self.surname}\n\
Средняя оценка за лекции: {round(avr_score, 1)}"

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f"Имя: {self.name}\n\
Фамилия: {self.surname}"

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