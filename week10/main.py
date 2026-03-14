# Go to sqliteonline.com and download sqlite.db, then move it to this folder lab 10

import function
import sqlite3

# Lab 10 - Open the SQL connection and create a cursor
# You need a cursor later to execute and fetch from the query
db_con = sqlite3.connect("sqlite.db")
print(db_con)
cursor = db_con.cursor()
print(cursor)
print("Database create and successfully connected to SQLite")

# First query to get all rows of the table
query1 = "SELECT * FROM demo"
print("---")
print("Query: " + str(query1))
cursor.execute(query1)
all_rows = cursor.fetchall()
for row in all_rows:
    print(row)

query2 = "SELECT sqlite_version()"
print("---")
print("Query: " + str(query2))
cursor.execute(query2)
row = cursor.fetchone()
print("SQLite version is " + str(row[0]))

# Use your functions on a query to get all the rows where name is Chart
query3 = "SELECT * FROM demo WHERE name='Chart'"
cursor = function.query_executor(cursor, query3)
function.query_responder(cursor, "fetchall")

# Prepared statement - You can create a statement before knowing all the values needed
print("Select which rows you want")
small_num = int(input("Type smaller number: "))
big_num = int(input("Type bigger number: "))

query5 = "SELECT * FROM demo WHERE id > ? AND id < ?;"
cursor.execute(query5, (small_num, big_num))
function.query_responder(cursor, "fetchmany", 4)

query6 = "SELECT * FROM demo WHERE id > 5 AND id < 8;"
cursor = function.query_executor(cursor, query6)
all_rows = function.query_responder(cursor, "fetchall")
print("The number of rows is: " + str(len(all_rows)))
for row in all_rows:
    print("The name of the row is: " + row[1])

# Lab 10 - Insert into a table
query7 = "INSERT INTO demo (id, name, hint) VALUES ('29', 'New Name', 'New Hint')"
cursor = function.query_executor(cursor, query7)
db_con.commit()

# Lab 10 - Update a table
query8 = "UPDATE demo SET name= 'Newest Name', hint='Newest hint' WHERE id='19'"
cursor = function.query_executor(cursor, query8)
db_con.commit()

db_con.close()
