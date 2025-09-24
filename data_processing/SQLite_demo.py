import sqlite3
import pandas as pd
try:
    #connect to DB and create a cursor
    sqliteConnection = sqlite3.connect('../databases/Chinook_Sqlite.sqlite')
    cursor = sqliteConnection.cursor()
    print("DB Init")
    #write a query and execute it with cursor
    query = 'SELECT * FROM InvoiceLine LIMIT 5;'
    cursor.execute(query)
    # lấy tên cột từ cursor.description
    columns = [desc[0] for desc in cursor.description]
    #fetch and output result
    df = pd.DataFrame(cursor.fetchall(), columns=columns)
    print(df)
    #close the cursor
    cursor.close()
#handle errors
except sqlite3.Error as error:
    print('Error occured - ', error)
#close DB Connection irrespective of success or failure
finally:
    if sqliteConnection:
        sqliteConnection.close()
        print('SQLite Connection closed')