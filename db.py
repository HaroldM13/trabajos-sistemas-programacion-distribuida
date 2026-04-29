import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="citas_db",
    user="postgres",
    password="1234"
)

cursor = conn.cursor()