import csv
from pathlib import Path

students = []
file_path = Path(__file__).with_name('students.csv')


def load_students():
    try:
        with open(file_path, 'r', encoding='utf-8', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append({
                    'id': row['id'],
                    'name': row['name'],
                    'math': float(row['math']),
                    'python': float(row['python']),
                    'database': float(row['database'])
                })
    except FileNotFoundError:
        pass


def save_students():
    with open(file_path, 'w', encoding='utf-8', newline='') as file:
        fields = ['id', 'name', 'math', 'python', 'database']
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(students)


def get_grade(subject):
    while True:
        try:
            grade = float(input(subject + ' grade: '))
            if 0 <= grade <= 100:
                return grade
            print('Grade must be between 0 and 100.')
        except ValueError:
            print('Please enter a valid number.')


def add_student():
    student_id = input('Student ID: ').strip()
    for student in students:
        if student['id'] == student_id:
            print('Student already exists.')
            return
    name = input('Student name: ').strip()
    if not student_id or not name:
        print('ID and name cannot be empty.')
        return
    student = {
        'id': student_id,
        'name': name,
        'math': get_grade('Math'),
        'python': get_grade('Python'),
        'database': get_grade('Database')
    }
    students.append(student)
    save_students()
    print('Student added successfully.')


def calculate_average(student):
    total = student['math'] + student['python'] + student['database']
    return total / 3


def display_student(student):
    average = calculate_average(student)
    print('\nID:', student['id'])
    print('Name:', student['name'])
    print('Math:', student['math'])
    print('Python:', student['python'])
    print('Database:', student['database'])
    print('Average:', round(average, 2))
    if average >= 50:
        print('Status: Pass')
    else:
        print('Status: Fail')


def display_all():
    if not students:
        print('No students found.')
        return
    for student in students:
        display_student(student)
        print('-' * 30)


def search_student():
    student_id = input('Enter student ID: ').strip()
    for student in students:
        if student['id'] == student_id:
            display_student(student)
            return
    print('Student not found.')


def delete_student():
    student_id = input('Enter student ID: ').strip()
    for student in students:
        if student['id'] == student_id:
            students.remove(student)
            save_students()
            print('Student deleted.')
            return
    print('Student not found.')


def show_statistics():
    if not students:
        print('No students found.')
        return
    total = 0
    passed = 0
    highest = students[0]
    lowest = students[0]
    for student in students:
        average = calculate_average(student)
        total += average
        if average >= 50:
            passed += 1
        if average > calculate_average(highest):
            highest = student
        if average < calculate_average(lowest):
            lowest = student
    print('\n--- Statistics ---')
    print('Total students:', len(students))
    print('Class average:', round(total / len(students), 2))
    print('Passed:', passed)
    print('Failed:', len(students) - passed)
    print('Top student:', highest['name'])
    print('Lowest student:', lowest['name'])
    for subject in ['math', 'python', 'database']:
        subject_total = 0
        for student in students:
            subject_total += student[subject]
        print(subject.capitalize(), 'average:', round(subject_total / len(students), 2))


load_students()

while True:
    print('\n===== Student Performance Analyzer =====')
    print('1. Add student')
    print('2. Display all students')
    print('3. Search for a student')
    print('4. Delete student')
    print('5. Show statistics')
    print('6. Exit')
    choice = input('Enter your choice: ')
    if choice == '1':
        add_student()
    elif choice == '2':
        display_all()
    elif choice == '3':
        search_student()
    elif choice == '4':
        delete_student()
    elif choice == '5':
        show_statistics()
    elif choice == '6':
        print('Goodbye!')
        break
    else:
        print('Invalid choice.')
