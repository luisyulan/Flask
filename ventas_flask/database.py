import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="ventas_db",
        cursorclass=pymysql.cursors.DictCursor
    )
