import pandas as pd
import numpy as np

df = pd.read_excel("Dataset for Data Analytics.xlsx")

print("Original dataset shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

print("\nDuplicate rows before:",
      df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicate rows after:",
      df.duplicated().sum())

print("\nDuplicate OrderIDs:",
      df["OrderID"].duplicated().sum())

text_columns = df.select_dtypes(
    include="object"
).columns

for column in text_columns:
    df[column] = df[column].apply(
        lambda x: x.strip()
        if isinstance(x, str)
        else x
    )

df["Date"] = pd.to_datetime(
    df["Date"],
    errors="coerce"
)

numeric_columns = [
    "Quantity",
    "UnitPrice",
    "ItemsInCart",
    "TotalPrice"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

df["UnitPrice"] = df["UnitPrice"].round(2)
df["TotalPrice"] = df["TotalPrice"].round(2)

calculated_total = (
    df["Quantity"] * df["UnitPrice"]
).round(2)

price_errors = (
    calculated_total != df["TotalPrice"].round(2)
)

print(
    "\nTotalPrice calculation errors:",
    price_errors.sum()
)

invalid_order_ids = (
    ~df["OrderID"]
    .astype(str)
    .str.fullmatch(r"ORD\d{6}")
).sum()

invalid_customer_ids = (
    ~df["CustomerID"]
    .astype(str)
    .str.fullmatch(r"C\d{5}")
).sum()

invalid_tracking_numbers = (
    ~df["TrackingNumber"]
    .astype(str)
    .str.fullmatch(r"TRK\d{8}")
).sum()

print("Invalid OrderIDs:", invalid_order_ids)
print("Invalid CustomerIDs:", invalid_customer_ids)
print(
    "Invalid Tracking Numbers:",
    invalid_tracking_numbers
)

print("\n========== FINAL QUALITY CHECK ==========")

print("Rows:", len(df))
print(
    "Missing values:",
    df.isnull().sum().sum()
)
print(
    "Duplicate rows:",
    df.duplicated().sum()
)
print(
    "Duplicate OrderIDs:",
    df["OrderID"].duplicated().sum()
)
print(
    "Invalid dates:",
    df["Date"].isnull().sum()
)

df.to_excel(
    "Cleaned_Dataset.xlsx",
    index=False
)

print("\nCleaned dataset saved successfully!")