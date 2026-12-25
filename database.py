import sqlite3

#--------------------------------------------------------------------------------------------------------
# USER TABLE CREATION

#connect
conn = sqlite3.connect("tasknest.db")
conn.execute("PRAGMA foreign_keys = ON")
c = conn.cursor()

#create the table
c.execute(
    """CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY, 
        name TEXT NOT NULL, 
        role TEXT NOT NULL CHECK (role IN ('head', 'member')  ))"""
)

# #insert the data
# c.execute("INSERT INTO users (name, role) VALUES ('John', 'head')")
# c.execute("INSERT INTO users (name, role) VALUES ('Sam', 'member')")

conn.commit()


c.execute("DELETE FROM users WHERE id > ?", (2,))
conn.commit()


c.execute("SELECT * FROM users")
users = c.fetchall()
print(users)



#--------------------------------------------------------------------------------------------------------
# TASK TABLE CREATION

c.execute(
    """CREATE TABLE IF NOT EXISTS tasks(
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    assigned_to INTEGER REFERENCES users(id),
    status TEXT NOT NULL CHECK (status IN ('completed', 'in_progress', 'pending')) DEFAULT 'pending',
    due_date TEXT,
    started_at TEXT,
    completed_at TEXT,
    description TEXT
    )""")

c.execute("""
            INSERT INTO tasks (title, assigned_to)
            VALUES ('Wash Dishes', 1)
        """)

c.execute("""
            INSERT INTO tasks (title, status)
            VALUES ('Vacuum', 'completed' )
        """)

c.execute("""
            INSERT INTO tasks (title, assigned_to)
            VALUES ('Clean Car', 2)
        """)

conn.commit()


c.execute("DELETE FROM tasks WHERE id > ?", (3,))
conn.commit()


c.execute("SELECT * FROM tasks")
tasks = c.fetchall()
task = c.fetchone()
print(tasks)



conn.close()
