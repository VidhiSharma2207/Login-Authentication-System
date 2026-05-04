import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",          # change if your username is different
    password="My_SQL2025",  # put your MySQL password
    database="login_system"
)

cursor = conn.cursor()

print("1. Register")
print("2. Login")

choice = input("Enter your choice (1/2): ")

# REGISTER
if choice == "1":
    username = input("Enter new username: ")
    password = input("Enter new password: ")

    sql = "INSERT INTO users (username, password) VALUES (%s, %s)"
    values = (username, password)

    cursor.execute(sql, values)
    conn.commit()

    print("Registration Successful ✅")

# LOGIN
elif choice == "2":
    username = input("Enter username: ")
    password = input("Enter password: ")

    sql = "SELECT * FROM users WHERE username=%s AND password=%s"
    values = (username, password)

    cursor.execute(sql, values)
    result = cursor.fetchone()

    if result:
        print("Login Successful ✅")
    else:
        print("Invalid Username or Password ❌")

else:
    print("Invalid Choice")

conn.close()