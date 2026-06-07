import pymysql

try:
    connection = pymysql.connect(
        host="cloudvault.cl04sm6eog0v.ap-south-1.rds.amazonaws.com",
        user="cloudvault",
        password="cloudvault123!",
        database="cloudvault",
        port=3306
    )

    print("Connected Successfully!")

    connection.close()

except Exception as e:
    print("Error:", e)