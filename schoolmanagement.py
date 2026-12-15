import mysql.connector
from getpass import getpass

password = getpass("MySQL password: ")
mydb = mysql.connector.connect(host="localhost", user="root", password=password)
mycursor = mydb.cursor()
mycursor.execute("USE annes_school")
mydb.commit()
print("                                        WELCOME TO ST. ANNE'S SCHOOL DATABASE")


def adds():
    while True:
        print("All information prompted are mandatory to be filled ")
        try:
            roll_no = int(input("enter roll no of student: "))
        except ValueError:
            print("data type incorrect")
            break
        name = input("enter name of student: ")
        try:
            c = int(input("enter class of student: "))
        except ValueError:
            print("data type incorrect")
            break
        gender = input("enter gender of student (M/F): ")
        if gender not in ('m', 'f', 'M', 'F'):
            print("invalid choice for gender")
            break
        try:
            marks = int(input("enter marks of students: "))
        except ValueError:
            print("data type incorrect")
            break
        try:
            mycursor.execute(
                "INSERT INTO annes_students VALUES (%s, %s, %s, %s, %s)",
                (roll_no, name, c, gender, marks))
            mydb.commit()
        except mysql.connector.Error:
            print("\nroll no already exists please try again")
            break
        print("student record has been saved successfully!")
        more = input("want to add more records y/n: ")
        if more not in ('n', 'y', 'N', 'Y'):
            print("invalid choice")
            break
        if more in ('n', 'N'):
            break


def addm():
    while True:
        try:
            i = int(input("enter id: "))
        except ValueError:
            print("data type incorrect")
            break
        sname = input("enter name of staff: ")
        gender = input("enter gender of staff (M/F): ")
        if gender not in ('m', 'f', 'M', 'F'):
            print("invalid choice for gender")
            break
        dep = input("enter department of staff: ")
        try:
            sal = int(input("enter salary of staff: "))
        except ValueError:
            print("data type incorrect")
            break
        try:
            mycursor.execute(
                "INSERT INTO annes_staff VALUES (%s, %s, %s, %s, %s)",
                (i, sname, gender, dep, sal))
            mydb.commit()
        except mysql.connector.Error:
            print("\nid already exists please try again")
            break
        print("staff record has been saved successfully!")
        c = input("want to continue y/n: ")
        if c not in ('n', 'y', 'N', 'Y'):
            print("invalid choice")
            break
        if c in ('n', 'N'):
            break


def ss():
    while True:
        try:
            roll_no = int(input("enter roll no of student: "))
        except ValueError:
            print("data type incorrect")
            break
        try:
            mycursor.execute("SELECT * FROM annes_students WHERE roll = %s", (roll_no,))
        except mysql.connector.Error:
            print("\nsome problem in data please try again")
            break
        d = mycursor.fetchone()
        if d is not None:
            print("roll no =", d[0], "|", "name =", d[1], "|", "class =", d[2], "|", "gender =", d[3], "|", "marks =", d[4])
        else:
            print("student not found")
        c = input("want to continue y/n: ")
        if c not in ('n', 'y', 'N', 'Y'):
            print("invalid choice")
            break
        if c in ('n', 'N'):
            break


def sm():
    while True:
        try:
            i = int(input("enter id of staff member: "))
        except ValueError:
            print("data type incorrect")
            break
        try:
            mycursor.execute("SELECT * FROM annes_staff WHERE id = %s", (i,))
        except mysql.connector.Error:
            print("\nsome problem in data please try again")
            break
        rows = mycursor.fetchall()
        if not rows:
            print("staff not found")
        else:
            for row in rows:
                print("id =", row[0], "|", "name =", row[1], "|", "gender =", row[2], "|", "department =", row[3], "|", "salary =", row[4])
            print("staff record found successfully!")
        c = input("want to continue y/n: ")
        if c not in ('n', 'y', 'N', 'Y'):
            print("invalid choice")
            break
        if c in ('n', 'N'):
            break


def rs():
    while True:
        try:
            roll_no = int(input("enter roll no of student: "))
        except ValueError:
            print("data type incorrect")
            break
        try:
            mycursor.execute("DELETE FROM annes_students WHERE roll = %s", (roll_no,))
            mydb.commit()
        except mysql.connector.Error:
            print("\nsome problem in data please try again")
            break
        if mycursor.rowcount == 0:
            print("student not found")
        else:
            print("student record has been deleted successfully!")
        c = input("want to continue y/n: ")
        if c not in ('n', 'y', 'N', 'Y'):
            print("invalid choice")
            break
        if c in ('n', 'N'):
            break


def rm():
    while True:
        try:
            i = int(input("enter id of staff: "))
        except ValueError:
            print("data type incorrect")
            break
        try:
            mycursor.execute("DELETE FROM annes_staff WHERE id = %s", (i,))
            mydb.commit()
        except mysql.connector.Error:
            print("\nsome problem in data please try again")
            break
        if mycursor.rowcount == 0:
            print("staff not found")
        else:
            print("staff record has been deleted successfully!")
        c = input("want to continue y/n: ")
        if c not in ('n', 'y', 'N', 'Y'):
            print("invalid choice")
            break
        if c in ('n', 'N'):
            break


def ds():
    mycursor.execute("SELECT * FROM annes_students")
    for row in mycursor.fetchall():
        print("roll no =", row[0], "|", "name =", row[1], "|", "class =", row[2], "|", "gender =", row[3], "|", "marks =", row[4])


def dm():
    mycursor.execute("SELECT * FROM annes_staff")
    for row in mycursor.fetchall():
        print("id =", row[0], "|", "name =", row[1], "|", "gender =", row[2], "|", "department =", row[3], "|", "salary =", row[4])


def us():
    while True:
        try:
            r = int(input("enter roll no: "))
            m = int(input("enter new marks: "))
        except ValueError:
            print("data type incorrect")
            break
        try:
            mycursor.execute("UPDATE annes_students SET marks = %s WHERE roll = %s", (m, r))
            mydb.commit()
        except mysql.connector.Error:
            print("\nsome problem in data please try again")
            break
        if mycursor.rowcount == 0:
            print("roll no not found")
        else:
            print("marks updated successfully!")
        c = input("want to continue y/n: ")
        if c not in ('n', 'y', 'N', 'Y'):
            print("invalid choice")
            break
        if c in ('n', 'N'):
            break


def um():
    while True:
        try:
            i = int(input("enter id: "))
            sal = int(input("enter new salary: "))
        except ValueError:
            print("data type incorrect")
            break
        try:
            mycursor.execute("UPDATE annes_staff SET salary = %s WHERE id = %s", (sal, i))
            mydb.commit()
        except mysql.connector.Error:
            print("\nsome problem in data please try again")
            break
        if mycursor.rowcount == 0:
            print("id not found")
        else:
            print("salary updated successfully!")
        c = input("want to continue y/n: ")
        if c not in ('n', 'y', 'N', 'Y'):
            print("invalid choice")
            break
        if c in ('n', 'N'):
            break


while True:
    print()
    print("1 = enter data for new student")
    print("2 = enter data for new staff")
    print("3 = search student data")
    print("4 = search data staff")
    print("5 = remove student record")
    print("6 = remove staff record")
    print("7 = display all students")
    print("8 = display all staff members")
    print("9 = update student marks")
    print("10 = update salary of staff")
    print("11 = exit")
    print()

    try:
        ch = int(input("enter your choice: "))
    except ValueError:
        print("invalid choice")
        continue

    if ch == 1:
        adds()
    elif ch == 2:
        addm()
    elif ch == 3:
        ss()
    elif ch == 4:
        sm()
    elif ch == 5:
        rs()
    elif ch == 6:
        rm()
    elif ch == 7:
        ds()
    elif ch == 8:
        dm()
    elif ch == 9:
        us()
    elif ch == 10:
        um()
    elif ch == 11:
        break
    else:
        print("invalid choice")

mydb.close()