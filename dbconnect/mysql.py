import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "password",
    database = "school_db"
)

mycursor = mydb.cursor()
mycursor.execute("SELECT name,grade FROM students WHERE grade>90")

results = mycursor.fetchall()

for x in results:
    print(x)

mydb.close()