import mysql.connector

# connect to mysql
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="subhr@16",
    database="school_db"
)

cursor = db.cursor()

def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    query = "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)"
    values = (name, age, course)
    cursor.execute(query, values)
    db.commit()
    print("Student Added Successfully!\n")

def view_students():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    print("\nID | Name | Age | Course")
    print("-----------------------------")
    for r in records:
        print(r)
    print()

def update_student():
    student_id = int(input("Enter Student ID to Update: "))
    new_course = input("Enter New Course: ")

    query = "UPDATE students SET course=%s WHERE id=%s"
    values = (new_course, student_id)
    cursor.execute(query, values)
    db.commit()
    print("Record Updated!\n")

def delete_student():
    student_id = int(input("Enter ID to Delete: "))

    query = "DELETE FROM students WHERE id=%s"
    cursor.execute(query, (student_id,))
    db.commit()
    print("Record Deleted!\n")


while True:
    print("----- Student Management System -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        update_student()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        break
    else:
        print("Invalid Choice!")
