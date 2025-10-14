import traceback

import mysql.connector

server="localhost"
port=3306
database="k23416_retail"
username="root"
password="@Obama123"
try:
    conn = mysql.connector.connect(
                    host=server,                        port=port,
                    database=database,
                    user=username,
                    password=password)
except:
    traceback.print_exc()
print("thành công")
print("--CRUD--")
#C1: dang nhap cho customer
def login_customer(email, password):
    cursor = conn.cursor()
    sql = "select * from customer where Email='"+email+"' and Password =" + password
    print(sql)
    cursor.execute(sql)
    dataset = cursor.fetchone()
    if dataset!=None:
        print(dataset)
    else:
        print("Login failed")
    cursor.close()
login_customer("daodao@gmail.com", "123")

#C2:
def login_employee(email, password):
    cursor = conn.cursor()
    sql = "select * from employee where Email=%s and Password =%s"
    val=(email, password)
    print(sql)
    cursor.execute(sql, val)
    dataset = cursor.fetchone()
    if dataset!=None:
        print(dataset)
    else:
        print("Login failed")
    cursor.close()
login_employee("obama@gmail.com",123)

