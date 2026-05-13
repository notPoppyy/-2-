import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    subject TEXT NOT NULL,
    grade INTEGER NOT NULL,
    FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE
)
""")

conn.commit()

def add_student():
    name = input("name: ")
    age = int(input("age: "))

    cursor.execute(
        "INSERT INTO students (name, age) VALUES (?, ?)",
        (name, age)
    )
    conn.commit()

def show_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    for student in students:
        print(student)

def update_student():
    student_id = int(input("student ID: "))
    name = input("new name: ")
    age = int(input("new age: "))

    cursor.execute(
        "UPDATE students SET name = ?, age = ? WHERE id = ?",
        (name, age, student_id)
    )
    conn.commit()

def delete_student():
    student_id = int(input("student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    conn.commit()

def add_grade():
    show_students()

    student_id = int(input("student ID: "))
    subject = input("subject: ")
    grade = int(input("grade: "))

    cursor.execute(
        "INSERT INTO grades (student_id, subject, grade) VALUES (?, ?, ?)",
        (student_id, subject, grade)
    )
    conn.commit()

def show_grades():
    cursor.execute("""
    SELECT students.name, grades.subject, grades.grade
    FROM grades
    JOIN students ON grades.student_id = students.id
    """)

    grades = cursor.fetchall()

    for item in grades:
        print(item)

while True:
    print("""
            1. add student
            2. all student view
            3. update student
            4. delete student
            5. grade student
            6. grade history
            7. exit
        """)

    choice = input("choose: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        add_grade()

    elif choice == "6":
        show_grades()
        
    elif choice == "7":
        break

conn.close()