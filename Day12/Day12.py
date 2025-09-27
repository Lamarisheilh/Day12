import pandas as pd; import matplotlib.pyplot as plt
print("Liberaries Imported Successfully")
df = pd.read_csv(r"c:\Users\ASUS\OneDrive\Documents\sales.csv");df.head()

df.dtypes
df.shape 

df.describe(include="all")
df.isna().sum()

print("Before conversion:", df["Quantity"].dtype)
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
print("After conversion:", df["Quantity"].dtype)

print(df["Date"])
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
print(df["Date"])

print(df["Product"])
df["Product"] = df["Product"].str.strip();
df = df.drop_duplicates(subset=["OrderID"])
print(df["Product"])

average = df["Price"].mean()
print("Average price of the products:", average)

df[["Price","Quantity"]].describe()

df.groupby("Product")["Price"].mean()

df.groupby("Product")["Quantity"].sum()

df.groupby("Product")["Price"].sum().sort_values().plot.bar(); plt.title("إجمالي الإيراد حسب المنتج"); plt.show()
df.groupby("Date")["Price"].sum().plot(); plt.title("الاتجاه الزمني للإيراد اليومي"); plt.xlabel("Date"); plt.ylabel("Revenue"); plt.show()
