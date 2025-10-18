import sqlite3



##connect to sqllite
connection=sqlite3.connect("student.db")

#create a cursor object to insert record, create table
cursor=connection.cursor()


##create the table

table_info="""
create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),SECTION VARCHAR(25), MARKS INT)
"""


cursor.execute(table_info)

#Insert some more records
# Insert multiple records
students = [
    ('krish', 'datascience', 'A', 90),
    ('john', 'machinelearning', 'B', 85),
    ('sara', 'deeplearning', 'A', 92),
    ('mike', 'datascience', 'C', 88)
]

cursor.executemany("INSERT INTO STUDENT VALUES (?, ?, ?, ?)", students)

#Display all the records
print("the insert records are")
data=cursor.execute('''select * from STUDENT''')

for row in data:
    print(row)


#commit changes in database and close connection
connection.commit()
connection.close()
