import numpy as np

data = np.array([
    [3, 1200, 200000],
    [5, 1800, 350000],
    [4, 1500, 250000],
    [6, 2200, 450000],
    [5, 2000, 400000]
])

filtered = data[data[:, 0] > 4]
avg = np.mean(filtered[:, 2])
print("Houses with more than 4 bedrooms:")
print(filtered)
print("Average Sale Price:", avg)
