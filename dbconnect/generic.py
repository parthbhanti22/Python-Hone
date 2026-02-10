import pyodbc

conn = pyodbc.connect(
    'DRIVER = {ODBC Driver 17 for SQL Server};'
    'SERVER = Localhost;'
    'DATABASE = TestDB;'
    'UID = user; PWD = password;'
)

cursor = conn.cursor()
cursor.extecute("SELECT * FROM Students")

for row in cursor:
    print(row)

conn.close()