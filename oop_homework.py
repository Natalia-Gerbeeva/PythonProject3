class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []
        self.finished_courses = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка: можно ставить оценки только лекторам'
        if course not in self.courses_in_progress or course not in lecturer.courses_attached:
            return 'Ошибка: курс не совпадает'
        lecturer.grades.setdefault(course, []).append(grade)

    def average_grade(self):
        grades = [g for grades_list in self.grades.values() for g in grades_list]
        return round(sum(grades) / len(grades), 2) if grades else 0

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {self.average_grade()}\n"
            f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
            f"Завершенные курсы: {', '.join(self.finished_courses)}"
        )

    def __lt__(self, other):
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        return self.average_grade() == other.average_grade()


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        grades = [g for grades_list in self.grades.values() for g in grades_list]
        return round(sum(grades) / len(grades), 2) if grades else 0

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за лекции: {self.average_grade()}"
        )

    def __lt__(self, other):
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        return self.average_grade() == other.average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            return 'Ошибка: можно ставить оценки только студентам'
        if course not in self.courses_attached or course not in student.courses_in_progress:
            return 'Ошибка: курс не совпадает'
        student.grades.setdefault(course, []).append(grade)

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


def average_student_grade(students, course):
    grades = []
    for student in students:
        grades.extend(student.grades.get(course, []))
    return round(sum(grades) / len(grades), 2) if grades else 0


def average_lecturer_grade(lecturers, course):
    grades = []
    for lecturer in lecturers:
        grades.extend(lecturer.grades.get(course, []))
    return round(sum(grades) / len(grades), 2) if grades else 0


student1 = Student('Алёхина', 'Ольга', 'Ж')
student2 = Student('Иванов', 'Иван', 'М')

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Пётр', 'Петров')

reviewer1 = Reviewer('Мария', 'Кузнецова')
reviewer2 = Reviewer('Алексей', 'Федоров')

student1.courses_in_progress += ['Python', 'Git']
student2.courses_in_progress += ['Python']

student1.finished_courses += ['Введение в программирование']
student2.finished_courses += ['Введение в программирование']

lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Python']

reviewer1.courses_attached += ['Python']
reviewer2.courses_attached += ['Git']

reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student2, 'Python', 9)
reviewer2.rate_hw(student1, 'Git', 8)

student1.rate_lecture(lecturer1, 'Python', 9)
student2.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer2, 'Python', 8)

print(student1)
print()
print(lecturer1)
print()
print(reviewer1)
print()
print('Средняя оценка студентов по Python:', average_student_grade([student1, student2], 'Python'))
print('Средняя оценка лекторов по Python:', average_lecturer_grade([lecturer1, lecturer2], 'Python'))

