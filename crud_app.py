from db import get_connection
import psycopg2
def add_employee():
    try:
        conn = get_connection()
        cur = conn.cursor()

        name = input("Enter name: ")
        email = input("Enter email: ")
        salary = int(input("Enter salary: "))
        dept_id = input("Enter dept id: ")

        query = """ INSERT INTO employee (name, email, salary, dept_id)
        VALUES (%s, %s, %s, %s)"""

        cur.execute(query, (name,email,salary, dept_id))
        conn.commit()

        print("Employee added")
        cur.close()
        conn.close()
    except Exception as e:
        print("Error",e)

def view_employees():
    try:
        conn = get_connection()
        cur = conn.cursor()

        query = "SELECT * FROM employee"
        cur.execute(query)

        rows = cur.fetchall()
        for row in rows:
            print(row)
        
        cur.close()
        conn.close()
    except Exception as e:
        print("Error:",e)

def update_employee():
    try:
        conn = get_connection()
        cur = conn.cursor()

        email = input("Enter employee email to update: ")

        print("What do you want to update")
        print("1. Name")
        print("2. Email")
        print("3. Salary")
        print("4. Dept ID")
        choice  = input("Enter  your choice: ")

        if choice == "1":
            new_name = input("Enter new name: ")
            query = "UPDATE employee SET name = %s WHERE email = %s"
            cur.execute(query,(new_name, email))
        
        elif choice == "2":
            new_email = input("Enter new email: ")
            query = "UPDATE employee SET email = %s WHERE email = %s"
            cur.execute(query,(new_email,email))
        
        elif choice =="3":
            new_salary = int(input("Enter new salary: "))
            query = "UPDATE employee SET salary = %s WHERE email = %s"
            cur.execute(query,(new_salary, email))

        elif choice == "4":
            new_dept = input("Enter new dept id: ")
            query = "UPDATE employee SET dept_id = %s WHERE email = %s"
            cur.execute(query, (new_dept, email))

        else:
            print("Invalid choice")
            cur.close()
            conn.close()
            return

        conn.commit()
        print("Employee updated successfully")

        cur.close()
        conn.close()
    
    except psycopg2.errors.UniqueViolation:
        conn.rollback()
        print("This email already exists. Please use another email.")
    
    
    except Exception as e:
        print("Error",e)

def delete_employee():
    try:
        conn = get_connection()
        cur = conn.cursor()

        email = input("Enter employee email to deleate: ")

        query = """DELETE FROM employee
        WHERE email = %s"""

        cur.execute(query,(email,))
        conn.commit()
        print("Employee deleated")

        cur.close()
        conn.close()
    except Exception as e:
        print("Error:", e)
    
while True:
    print("\n1. Add Employee" )
    print("2. View Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        update_employee()
    elif choice == "4":
        delete_employee()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice")














