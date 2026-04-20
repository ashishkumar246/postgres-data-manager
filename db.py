from db_setup import get_connection

conn = get_connection()
cur = conn.cursor()

#Employee table
create_table_query = """
CREATE TABLE IF NOT EXISTS employee (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    salary INT,
    dept_id VARCHAR(50)
);
"""

#Users table

create_users_table = """
CREATE TABLE IF NOT EXISTS  users(
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password_hash VARCHAR(255)
);
"""
#Execute both 
cur.execute(create_table_query)
cur.execute(create_users_table)

conn.commit()

print("Table created / already exists")

cur.close()
conn.close()








