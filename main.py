import mysql.connector
my_db=mysql.connector.connect(
    host="localhost",
    user="pyuser",
    password="Root@123",
    database="student_db"
)
cursor=my_db.cursor()
def add_student():
    name=input("enter the name of student:")
    age=int(input("enter the age: "))
    marks=int(input("enter the marks: "))
    sql="insert into students (name,age,marks) values(%s,%s,%s)"
    values=(name,age,marks)
    cursor.execute(sql,values)
    my_db.commit()
    print("student added sucessfully \n")
def view_student():
    cursor.execute("select * from students")
    data=cursor.fetchall()
    print("\n all students:")
    for row in data:
        print(row)
    print()
def search_student():
    student_id=int(input("enter a student id:"))
    sql="select *from students where id=%s"
    cursor.execute(sql,(student_id,))
    data=cursor.fetchone()
    if data:
        print("\nStudent Found:", data, "\n")
    else:
        print("\nNo student found with this ID\n")
def update_student():
    student_id = int(input("Enter student ID to update: "))

    # Check if student exists
    cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
    data = cursor.fetchone()

    if not data:
        print("\nNo student found with this ID\n")
        return

    print("\nCurrent details:", data)

    # Ask new details
    new_name = input("Enter new name: ")
    new_age = int(input("Enter new age: "))
    new_marks = int(input("Enter new marks: "))

    sql = "UPDATE students SET name = %s, age = %s, marks = %s WHERE id = %s"
    values = (new_name, new_age, new_marks, student_id)

    cursor.execute(sql, values)
    my_db.commit()

    print("\nStudent updated successfully!\n")


while True:
    print("1.add student")
    print("2.view student")
    print("3.search student")
    print("4.update student data")
    print("5.exit")
    choice=input("enter your choice:")
    if choice=="1":
        add_student()
    elif choice=="2":
        view_student()
    elif choice=="3":
        search_student()
    elif choice=="4":
        update_student()
    elif choice=="5":
        break
    else:
        print("Invalid choice")

my_db.close()
cursor.close()
