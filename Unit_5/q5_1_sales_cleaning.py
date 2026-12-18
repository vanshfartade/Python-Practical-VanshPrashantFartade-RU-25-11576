# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
# Unit: 5
# Question Number: 5.1

from pathlib import Path
import pandas as pd

FOLDER = Path(__file__).resolve().parent


def sample_data():
    rows = [
        (101, "North", "Stationery", "Notebook", 5, 70),
        (102, "South", "Electronics", "Mouse", 2, 450),
        (103, "East", "Stationery", "Pen", 12, 15),
        (104, "West", "Electronics", "Keyboard", 1, 950),
        (105, "North", "Books", "Atlas", 3, 350),
        (106, "South", "Books", "Dictionary", 4, 250),
        (107, "East", "Electronics", "Mouse", None, 450),
        (108, "West", "Stationery", "Marker", 8, 40),
        (109, "North", "Electronics", "Cable", 6, 150),
        (110, "East", "Books", "Atlas", 2, 350),
        (111, "South", "Stationery", "Notebook", 7, 70),
        (112, None, "Books", "Handbook", 3, None),
        (113, "West", "Electronics", "Mouse", 4, 450),
        (114, "North", "Books", "Guide", 2, 300),
        (115, "South", "Electronics", "Cable", 5, 150),
        (116, "North", "Stationery", "Pencil", 9, 10),
    ]
    columns = ["Order_ID", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    data = pd.DataFrame(rows, columns=columns)
    data.insert(1, "Date", pd.date_range("2026-11-01", periods=len(data)))
    return pd.concat([data, data.iloc[[1, 8]]], ignore_index=True)


def main():
    raw = sample_data()
    raw.to_csv(FOLDER / "orders_raw.csv", index=False)
    sales = raw.drop_duplicates().copy()
    for column in ["Units_Sold", "Unit_Price"]:
        sales[column] = sales[column].fillna(sales[column].median())
    sales["Region"] = sales["Region"].fillna(sales["Region"].mode().iloc[0])
    sales = sales.set_index("Order_ID")
    # Series multiplication matches order IDs even when the price index is reversed.
    prices = sales["Unit_Price"].sort_index(ascending=False)
    sales["Total_Sales"] = sales["Units_Sold"] * prices
    sales.to_csv(FOLDER / "orders_clean.csv")
    print("Duplicates removed:", len(raw) - len(sales))
    print("Orders worth at least Rs. 1000:")
    print(sales.loc[sales["Total_Sales"] >= 1000, ["Product", "Total_Sales"]])
    print("First five orders:\n", sales.iloc[:5])
    print("Descriptive statistics:\n", sales.describe().round(2))
    for keys in [["Region"], ["Category"], ["Region", "Category"]]:
        summary = sales.groupby(keys)["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
        print("Sales by", " and ".join(keys), "\n", summary)
        if len(keys) == 2:
            summary.to_csv(FOLDER / "region_category.csv")


if __name__ == "__main__":
    main()
