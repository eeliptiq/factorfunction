import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import helpers

simple = LinearSegmentedColormap.from_list("my_cmap",
                                           ["#FF0895", "#FFFFFF", "#08FF95"])

size = 13
primes = helpers.pritchard(size**2)

def int_coord(x: int, y: int, size: int) -> int | None:
    if x >= size or y >= size:
        return None
    return y*size + x + 1

def pcount(k: int) -> int:
    odd = False
    for p in primes:
        if k % p == 0:
            odd = not odd
        if k % (p**2) == 0:
            return 0
    if odd: return 1
    if not odd: return -1

arr = None

for y in range(size):
    new_row = []
    for x in range(size):
        k = int_coord(y, x, size)
        new_row.append([pcount(k)])
    if arr is not None:
        arr = np.append(arr, new_row, axis=1)
    else:
        arr = np.array(new_row)

rows = []
for i in range(size):
    rows.append(str(i*size) + "+")
cols = []
for j in range(size):
    cols.append(j+1)

df = pd.DataFrame(arr, index=rows, columns=cols)

hm = sns.heatmap(df, vmin=-1, vmax=1, center=0, cmap=simple)
plt.show()
