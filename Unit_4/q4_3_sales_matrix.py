# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
# Unit: 4
# Question Number: 4.3

from pathlib import Path
import numpy as np

FOLDER = Path(__file__).resolve().parent


def show_stats(values, axis, label):
    stats = np.column_stack((
        values.sum(axis=axis), values.mean(axis=axis),
        values.std(axis=axis), values.argmax(axis=axis) + 1
    ))
    print(f"\n{label:>6}      Sum      Mean       Std   Peak position (1-based)")
    for i, (total, mean, std, peak) in enumerate(stats, start=1):
        print(f"{i:6} {total:8.0f} {mean:9.2f} {std:9.2f} {peak:8.0f}")


def main():
    rng = np.random.default_rng(42)
    raw = rng.integers(200, 2001, size=120).astype(float)
    sales = raw.reshape(30, 4)
    sales[2, 1], sales[16, 3] = -1, np.nan
    invalid = ~np.isfinite(sales) | (sales < 0)
    medians = np.ma.median(np.ma.array(sales, mask=invalid), axis=0)
    clean = np.where(invalid, medians.filled(0), sales)
    blocks = clean.reshape(3, 10, 4)
    print("Replaced values:", invalid.sum())
    print("Second ten-day block:\n", blocks[1])
    print("Store 3, week 2:", clean[7:14, 2])
    show_stats(clean, axis=1, label="Day")
    show_stats(clean, axis=0, label="Store")
    cutoff = np.percentile(clean, 90)
    print(f"Sales above the 90th percentile ({cutoff:.2f}):", clean[clean > cutoff])
    # Each day's total is broadcast across its four stores.
    share = clean / clean.sum(axis=1, keepdims=True) * 100
    print("Daily store shares (%):\n", share.round(2))
    for name, data in [("sales_raw", sales), ("sales_clean", clean), ("shares_pct", share)]:
        np.savetxt(FOLDER / f"{name}.csv", data, delimiter=",", fmt="%.2f",
                   header="Store_1,Store_2,Store_3,Store_4", comments="")


if __name__ == "__main__":
    main()
