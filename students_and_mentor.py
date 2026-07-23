class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecturer(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer)
                and course in self.courses_in_progress
                and course in lecturer.courses_attached):
            if 1 <= grade <= 10:
                if course in lecturer.grades:
                    lecturer.grades[course].append(grade)
                else:
                    lecturer.grades[course] = [grade]
            else:
                return 'Ошибка: оценка должна быть от 1 до 10'
        else:
            return 'Ошибка'

    def _get_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = [g for grades_list in self.grades.values() for g in grades_list]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self._get_avg_grade()
        in_prog = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет'
        fin = ', '.join(self.finished_courses) if self.finished_courses else 'Нет'
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {avg:.1f}\nКурсы в процессе изучения: {in_prog}\nЗавершенные курсы: {fin}"

    def __lt__(self, other):
        if not isinstance(other, Student):
            return 'Ошибка: сравнивать можно только студентов с студентами'
        return self._get_avg_grade() < other._get_avg_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _get_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = [g for grades_list in self.grades.values() for g in grades_list]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self._get_avg_grade()
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg:.1f}"

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return 'Ошибка: сравнивать можно только лекторов с лекторами'
        return self._get_avg_grade() < other._get_avg_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student)
                and course in self.courses_attached
                and course in student.courses_in_progress):
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


def avg_student_grade(students_list, course_name):
    total_grades = []
    for student in students_list:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


def avg_lecturer_grade(lecturers_list, course_name):
    total_grades = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


# Проверка работы

student1 = Student('Алёна', 'Зайцева', 'ж')
student2 = Student('Денис', 'Смирнов', 'м')

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Олег', 'Булыгин')

reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Сергей', 'Сидоров')

student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']
student2.courses_in_progress += ['Python']

lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Python', 'Git']

reviewer1.courses_attached += ['Python']
reviewer2.courses_attached += ['Git']

reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student2, 'Python', 8)

reviewer2.rate_hw(student1, 'Git', 10)

student1.rate_lecturer(lecturer1, 'Python', 10)
student1.rate_lecturer(lecturer2, 'Python', 9)
student1.rate_lecturer(lecturer2, 'Git', 10)

student2.rate_lecturer(lecturer1, 'Python', 8)

print("=== РЕВЬЮЕРЫ ===")
print(reviewer1)
print()
print(reviewer2)

print("\n=== ЛЕКТОРЫ ===")
print(lecturer1)
print()
print(lecturer2)

print("\n=== СТУДЕНТЫ ===")
print(student1)
print()
print(student2)

print("\n=== СРАВНЕНИЯ ===")
print(f"Лектор1 учит лучше Лектора2? {lecturer1 > lecturer2}")
print(f"Студент1 учится лучше Студента2? {student1 > student2}")

all_students = [student1, student2]
all_lecturers = [lecturer1, lecturer2]

print("\n=== СРЕДНИЕ ОЦЕНКИ ПО КУРСАМ ===")
avg_st_py = avg_student_grade(all_students, 'Python')
avg_lec_py = avg_lecturer_grade(all_lecturers, 'Python')

print(f"Средняя оценка студентов по курсу Python: {avg_st_py:.1f}")
print(f"Средняя оценка лекторов по курсу Python: {avg_lec_py:.1f}")
# Проверка отказов
print("\n=== ПРОВЕРКА ОТКАЗОВ ===")

# Ошибка по роли
print("1. Попытка выставить оценку лектору проверяющим:")
res_role = reviewer1.rate_hw(lecturer1, 'Python', 10)
print(f"Результат: {res_role}")

# Ошибка по курсу
print("\n2. Попытка выставить оценку за курс, которого нет у студента:")
res_course = reviewer1.rate_hw(student1, 'Java', 10)
print(f"Результат: {res_course}")
