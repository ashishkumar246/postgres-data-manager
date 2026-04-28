from db_setup import get_connection
import psycopg2
import bcrypt
import re


password_pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$"
email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"


def registration(full_name, email, password, confirm_password):
    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        if not re.fullmatch(email_pattern, email):
            return {"success": False, "message": "Invalid email format"}

        if password != confirm_password:
            return {"success": False, "message": "Passwords do not match"}

        if not re.fullmatch(password_pattern, password):
            return {
                "success": False,
                "message": "Password must contain at least 8 characters, one uppercase letter, one lowercase letter, one number, and one special character"
            }

        check_query = "SELECT * FROM users WHERE email = %s"
        cur.execute(check_query, (email,))
        existing_user = cur.fetchone()

        if existing_user:
            return {"success": False, "message": "User already registered with this email"}

        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        query = """
        INSERT INTO users (full_name, email, password_hash)
        VALUES (%s, %s, %s)
        """
        cur.execute(query, (full_name, email, password_hash))
        conn.commit()

        return {"success": True, "message": "Registration successful"}

    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def login(email, password):
    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        query = "SELECT password_hash FROM users WHERE email = %s"
        cur.execute(query, (email,))
        user = cur.fetchone()

        if user is None:
            return {"success": False, "message": "User not found"}

        stored_hash = user[0]

        if bcrypt.checkpw(password.encode("utf-8"), stored_hash.encode("utf-8")):
            return {"success": True, "message": "Login successful"}
        else:
            return {"success": False, "message": "Invalid password"}

    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def add_employee(name, email, salary, dept_id):
    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        query = """
        INSERT INTO employee (name, email, salary, dept_id)
        VALUES (%s, %s, %s, %s)
        """
        cur.execute(query, (name, email, salary, dept_id))
        conn.commit()

        return {"success": True, "message": "Employee added"}

    except psycopg2.errors.UniqueViolation:
        if conn:
            conn.rollback()
        return {"success": False, "message": "Employee email already exists"}

    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def view_employees():
    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        query = "SELECT id, name, email, salary, dept_id FROM employee"
        cur.execute(query)
        rows = cur.fetchall()

        employees = []
        for row in rows:
            employees.append({
                "id": row[0],
                "name": row[1],
                "email": row[2],
                "salary": row[3],
                "dept_id": row[4]
            })

        return {"success": True, "data": employees}

    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def update_employee(email, new_name=None, new_email=None, new_salary=None, new_dept_id=None):
    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        fields = []
        values = []

        if new_name is not None:
            fields.append("name = %s")
            values.append(new_name)

        if new_email is not None:
            fields.append("email = %s")
            values.append(new_email)

        if new_salary is not None:
            fields.append("salary = %s")
            values.append(new_salary)

        if new_dept_id is not None:
            fields.append("dept_id = %s")
            values.append(new_dept_id)

        if not fields:
            return {"success": False, "message": "No fields provided for update"}

        values.append(email)

        query = f"""
        UPDATE employee
        SET {', '.join(fields)}
        WHERE email = %s
        """
        cur.execute(query, tuple(values))

        if cur.rowcount == 0:
            return {"success": False, "message": "Employee not found"}

        conn.commit()
        return {"success": True, "message": "Employee updated successfully"}

    except psycopg2.errors.UniqueViolation:
        if conn:
            conn.rollback()
        return {"success": False, "message": "This email already exists. Please use another email."}

    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def delete_employee(email):
    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        query = "DELETE FROM employee WHERE email = %s"
        cur.execute(query, (email,))

        if cur.rowcount == 0:
            return {"success": False, "message": "Employee not found"}

        conn.commit()
        return {"success": True, "message": "Employee deleted"}

    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

def view_registered_users():
    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        query = "SELECT id, full_name, email FROM users"
        cur.execute(query)
        rows = cur.fetchall()

        users = []
        for row in rows:
            users.append({
                "id": row[0],
                "full_name": row[1],
                "email": row[2]
            })

        return {
            "success": True,
            "total_users": len(users),
            "data": users
        }

    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()