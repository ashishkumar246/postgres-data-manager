from db_setup import get_connection
import psycopg2
import bcrypt
import re
import pwinput
password_pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$" 
email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

def registration():
    conn = None
    cur = None
    try:
        conn = get_connection()
        cur = conn.cursor()


        full_name = input("Enter full name: ")
        email = input("Enter email: ")
        if not re.fullmatch(email_pattern, email):
            print("Invalid email format")
            return
        password = pwinput.pwinput(prompt="Enter password: ", mask ="*")
        confirm_password = pwinput.pwinput(prompt = "Re-enter password: ",mask ="*")
   
        if password != confirm_password:
            print("Password do not match")
            return  # function stops immediately 
        
        if not re.fullmatch(password_pattern, password):
            print("Password must contain at least 8 characters, one uppercase letter, one lowercase letter, one number, and one special character")
            return
        
        check_query = "SELECT * FROM users WHERE email = %s"
        cur.execute(check_query, (email,))
        existing_user = cur.fetchone()


        if existing_user:
            print("User already registered with this email")
            return
        
        
        password_hash = bcrypt.hashpw(
            password.encode('utf-8'), 
            bcrypt.gensalt()
        ).decode('utf-8')


        query = """ INSERT INTO users (full_name, email, 
password_hash) 
        VALUES (%s, %s, %s )"""
    
        cur.execute(query, (full_name, email, password_hash))
        conn.commit()


        print("Registration successful")
    except Exception as e:
        print("Error:", e)


    finally: 
        if cur:
            cur.close()
        if conn:
            conn.close()        

def login():
    conn = None
    cur = None
    try:
        conn = get_connection()
        cur = conn.cursor()
        
        email = input("Enter mail: ")
        password = input("Enter password: ")

        query = "SELECT password_hash FROM users WHERE email = %s"
        cur.execute(query, (email,))
        user = cur.fetchone()

        if user is None:
            print("User not found")
            return False

        stored_hash = user[0]

        if bcrypt.checkpw(password.encode('utf-8'), stored_hash.encode('utf-8')):
            print("Login successful")
            return True
        else:
            print("Invalid password")
            return False
    except Exception as e:
        print("Error:",e)
    
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()
    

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
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        registration()
    elif choice == "2":
        success = login()   
    
        if success:
            while True:
                print("\n1. Add Employee" )
                print("2. View Employees")
                print("3. Update Employee")
                print("4. Delete Employee")
                print("5. Exit")

                emp_choice = input("Enter your choice: ")

                if emp_choice == "1":
                    add_employee()
                elif emp_choice == "2":
                    view_employees()
                elif emp_choice == "3":
                    update_employee()
                elif emp_choice == "4":
                    delete_employee()
                elif emp_choice == "5":
                    print("Exited")
                    break
                else:
                    print("Invalid choice")

    elif choice == "3":
        print("Exited")
        break
    else: 
        print("Invalid choice")