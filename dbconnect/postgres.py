import psycopg2

try:
    conn = psycopg2.connect(
        database = "testdb", user = "postgres",
        password = "password", host = "127.0.0.1",port = "5432"
    )

    cursor = conn.cursor()
    cursor.execute("Insert INTO users (name,age) VALUES (%s,%s)",("Alice",30))

    conn.commit()
    print("Data inserted successfully")

except(Exception, psycopg2.Error) as error:
    print("Error while fetching data from PostgreSQL", error)

finally:
    if conn: cursor.close(); conn.close()  