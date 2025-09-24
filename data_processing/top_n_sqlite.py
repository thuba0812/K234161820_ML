import sqlite3
import pandas as pd

def top_n_customers(db_path, n):
    with sqlite3.connect(db_path) as conn:
        # lấy trực tiếp dữ liệu thành DataFrame
        df = pd.read_sql_query("SELECT CustomerId, Total FROM Invoice;", conn)
        # tính tổng, sắp xếp, lấy top n
        return df.groupby("CustomerId", as_index=False)["Total"].sum().sort_values("Total", ascending=False).head(n)


print(top_n_customers("../databases/Chinook_Sqlite.sqlite", 10))
