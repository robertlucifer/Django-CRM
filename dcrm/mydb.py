import mysql.connector
database = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    passwd = 'Lucifer@18122003'
)
cursorObject = database.cursor()

cursorObject.execute("CREATE DATABASE luciferco")