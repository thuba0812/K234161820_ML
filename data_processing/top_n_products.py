import pandas as pd

def get_top_products(file_path, top_n):
    # Đọc file CSV
    df = pd.read_csv(file_path)

    # Tính trị giá bán ra (Revenue) cho từng dòng
    df["Revenue"] = df["UnitPrice"] * df["Quantity"] * (1 - df["Discount"])

    # Gom nhóm theo ProductID và cộng dồn Revenue
    product_revenue = df.groupby("ProductID")["Revenue"].sum().reset_index()

    # Sắp xếp giảm dần và lấy top N
    top_products = product_revenue.sort_values(by="Revenue", ascending=False).head(top_n)

    # Reset index để loại bỏ cột số thừa
    top_products = top_products.reset_index(drop=True)

    return top_products

file_path = "../dataset/SalesTransaction/SalesTransactions.csv"
top3 = get_top_products(file_path, 3)
print("Top 3 sản phẩm có trị giá bán ra cao nhất:")
print(top3.to_string(index=False))
