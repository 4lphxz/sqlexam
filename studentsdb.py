import mysql.connector
class studentmanagement:

    def __init__(self):
        self.con=mysql.connector.connect(user='root',password='root',host='localhost',database='student1')
        self.cursor=self.con.cursor()

    def insert(self,student_id,name,age,course,mark):
        query="insert into students(student_id,name,age,course,mark)values(%s,%s,%s,%s,%s);"
        data=(student_id,name,age,course,mark)
        self.cursor.execute(query,data)
        self.con.commit()

    def displayall(self):
        query="select * from students"
        self.cursor.execute(query)
        records=self.cursor.fetchall()
        if records:
            for row in records:
                print(row)
        else:
            print("no records left")

    def search(self,student_id):
        query="select * from students where student_id=%s"
        data=(student_id,)
        self.cursor.execute(query,data)
        record=self.cursor.fetchone()
        if record:
            print(record)
        else:
            print("student not found")

    def update(self,id,new_mark):
        query="update students set mark=%s where student_id=%s"
        data=(new_mark,id)
        self.cursor.execute(query,data)
        self.con.commit()
        if self.cursor.rowcount > 0:
            print("1 record Updated successfully ")
        else:
            print("record not updated ")



    def delete(self,student_id):
        query="delete from students where student_id=%s;"
        data=(student_id,)
        self.cursor.execute(query,data)
        self.con.commit()
        if self.cursor.rowcount>0:
            print("record deleted successfully")
        else:
            print("no record exist")

    def above(self):
        query="select name,mark from students where mark >80"
        self.cursor.execute(query)
        records = self.cursor.fetchall()
        if records:
            for row in records:
                print(row)
        else:
            print("no records above 80")

    def count(self):
        query="select count(*),course from students group by course"
        self.cursor.execute(query)
        records = self.cursor.fetchall()
        if records:
            for row in records:
                print(row)
        else:
            print("no students found")


s=studentmanagement()

while True:
    print("1.insert student details")
    print("2.display all student records")
    print("3.search by id")
    print("4.update mark using id")
    print("5.delete student using id")
    print("6.above 80")
    print("7.course count")
    print("8.Exit")

    choice = int(input("Enter your choice "))

    if choice == 1:

        student_id = int(input("enter student id"))
        name = input("enter student name")
        age = int(input("enter age"))
        course = input("enter course")
        mark = int(input("enter mark"))

        s.insert(student_id,name,age,course,mark)
        print("student added")

    elif choice == 2:
        s.displayall()

    elif choice == 3:
        student_id = int(input("Enter id"))
        s.search(student_id)

    elif choice == 4:
        student_id = int(input("Enter id: "))
        new_mark = float(input("Enter new mark: "))
        s.update(student_id, new_mark)

    elif choice == 5:
        student_id = int(input("Enter id"))
        s.delete(student_id)

    elif choice == 6:
        s.above()

    elif choice == 7:
        s.count()

    elif choice == 8:
        break

    else:
        print("Invalid choice! Please try again.")