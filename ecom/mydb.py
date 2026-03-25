import mysql.connector

dataBase = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database="fullEcom"
)

cursorObject = dataBase.cursor()

cursorObject.execute("CREATE DATABASE fullEcom")
