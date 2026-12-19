# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 4
# Question Number: 4.3
# NumPy Numerical Weather/Sales Matrix Analyzer
# Simulate a 30-day dataset of 4 stores/cities by creating a 1D
# NumPy array of 120 random values and reshaping it into a
# (30, 4) matrix (plus a (3, 10, 4) weekly view).
# Compute row-wise/column-wise statistics (sum, mean, std,
# argmax), extract specific week/store slices, use boolean
# indexing to isolate outliers above the 90th percentile, apply
# broadcasting to normalize/convert values (e.g., percentage
# share or tax), and replace invalid values with masked
# medians.

import numpy as np
from pathlib import Path

folder = Path(__file__).resolve().parent
rng = np.random.default_rng(42)
values = rng.integers(100, 500, 120).astype(float)
sales = values.reshape(30, 4)
weekly = sales.reshape(3, 10, 4)  # Three 10-day blocks, as requested.
print("Matrix:", sales)
print("Weekly shape:", weekly.shape)

for axis, label in [(1, "Row-wise"), (0, "Column-wise")]:
    print(label, "sum:", sales.sum(axis=axis))
    print(label, "mean:", sales.mean(axis=axis))
    print(label, "std:", sales.std(axis=axis))
    print(label, "argmax:", sales.argmax(axis=axis))

print("First 10-day block:", weekly[0])
print("Second store, days 11-20:", sales[10:20, 1])
limit = np.percentile(sales, 90)
print("90th percentile:", limit)
print("Outliers:", sales[sales > limit])

# Broadcasting: divide each store column by its total.
print("Percentage share per store:", np.round(sales / sales.sum(axis=0) * 100, 2))

# Simulate two invalid entries and fill with the valid column medians.
dirty = sales.copy()
dirty[0, 0] = -1
dirty[1, 2] = np.nan
invalid = ~np.isfinite(dirty) | (dirty < 0)
medians = np.ma.median(np.ma.array(dirty, mask=invalid), axis=0).filled(0)
clean = np.where(invalid, medians, dirty)
print("Column medians:", medians)
print("Corrected matrix:", clean)
np.savetxt(folder / "sales_matrix.csv", sales, delimiter=",", fmt="%.2f", header="Store_1,Store_2,Store_3,Store_4", comments="")
np.savetxt(folder / "sales_matrix_clean.csv", clean, delimiter=",", fmt="%.2f", header="Store_1,Store_2,Store_3,Store_4", comments="")
