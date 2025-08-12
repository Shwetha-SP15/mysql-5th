import mysql.connector

# === STEP 1: Connect to the database ===
conn = mysql.connector.connect(
    host="localhost",
    user="root",        # <-- change
    password="root",    # <-- change
    database="ADBMS"     # <-- change (e.g., "college")
)
cursor = conn.cursor()

# === STEP 2: Run all queries in order ===

# 1. Insert
insert_query = "INSERT INTO instrucor (ID, name, dept_name, salary) VALUES (%s, %s, %s, %s)"
insert_values = ('10215', 'Smith', 'Biology', 66000)
cursor.execute(insert_query, insert_values)
conn.commit()
print("1. Inserted:", insert_values)

# 2. Delete
delete_query = "DELETE FROM instrucor WHERE ID=%s AND name=%s AND dept_name=%s AND salary=%s"
delete_values = ('10215', 'Smith', 'Biology', 66000)
cursor.execute(delete_query, delete_values)
conn.commit()
print("2. Deleted:", delete_values)

# 3. Select where dept_name = 'History'
cursor.execute("SELECT * FROM instrucor WHERE dept_name='History'")
print("\n3. Instructors in History Department:")
for row in cursor.fetchall():
    print(row)
cursor.fetchall() 

# 4. Cartesian product
cursor.execute("SELECT * FROM instrucor, Teaches")
print("\n4. Cartesian Product of instructor x teaches (first 10 rows):")
for row in cursor.fetchmany(10):
    print(row)
cursor.fetchall() 

# 5. Instructors who taught some course and the course_id
cursor.execute("""
SELECT DISTINCT I.name, T.course_id
FROM instrucor I
JOIN Teaches T ON I.ID = T.ID
""")
print("\n5. Instructors who taught some course:")
for row in cursor.fetchall():
    print(row)

# 6. Names including 'dar'
cursor.execute("SELECT name FROM instrucor WHERE name LIKE '%dar%'")
print("\n6. Instructors with 'dar' in their name:")
for row in cursor.fetchall():
    print(row)

# 7. Salary between 90,000 and 100,000
cursor.execute("SELECT name, salary FROM instrucor WHERE salary BETWEEN 90000 AND 100000")
print("\n7. Instructors with salary between 90,000 and 100,000:")
for row in cursor.fetchall():
    print(row)

# === STEP 3: Close connection ===
cursor.close()
conn.close()
print("\n✅ All queries executed successfully")
