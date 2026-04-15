from db import get_connection

conn = get_connection()
cur = conn.cursor()

create_table_query = """
CREATE TABLE IF NOT EXISTS employee (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    salary INT,
    dept_id VARCHAR(50)
);
"""

cur.execute(create_table_query)
conn.commit()

print("Table created / already exists")

cur.close()
conn.close()