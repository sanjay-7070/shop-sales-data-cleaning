import pandas as pd

# Reading the File
df = pd.read_csv("sales-cleaning/shop_sales_messy.csv")

#Removing the white spaces and changing into UPPERCASE
df['payment_method'] = (df['payment_method'].str.strip()).str.upper()

#Removing the white spaces and changing into lowercase
df['product'] = (df['product'].str.strip()).str.lower()

#Correcting Dates
slash = df["date"].str.contains("/")
d1 = pd.to_datetime(df.loc[slash, "date"], format="%d/%m/%Y")     # the slash dates
d2 = pd.to_datetime(df.loc[~slash, "date"], format="%Y-%m-%d")    # the dash dates
df["date"] = pd.concat([d1, d2]).sort_index()

#Changing prices to an appropriate Format
df['price'] = pd.to_numeric(df['price'].str.replace('Rs. ',''))
df["price"] = df["price"].fillna( df.groupby("product")["price"].transform("median") )

#Dropping duplicates of id column
df = df.drop_duplicates(subset=["sale_id"])
df = df.dropna(subset=["quantity"])

#Changing Qty to INTEGER type
df["quantity"] = df["quantity"].astype(int)

#Saving to FILE
df.to_csv("shop_sales_cleaned.csv", index=False)

#SUMMARY
print("Rows after cleaning:", len(df))
print("Missing values:", df.isna().sum().sum())