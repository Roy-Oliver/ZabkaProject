from distance_matrix_func import distance
import pandas as pd
import numpy as np
import itertools
import time

filename = "5.1 Distance Matrx Less than 5 km.xlsx"

df = pd.read_excel(filename)
locations = list(zip(df["lat"], df["long"]))
locationsxlocations = list(itertools.product(locations, locations))
#locationsxlocations = [loc for loc in locationsxlocations if locations.index(loc[0]) < locations.index(loc[1])]



#df2 = pd.read_excel("5.X Distances Test 25 Points only.xlsx", index_col=0)
df2 = pd.DataFrame(index=locations, columns=locations)
print(df2)

count = 0
for slice in np.array_split(locationsxlocations, len(locationsxlocations) // 4 + (len(locationsxlocations) % 4 != 0)):
    origin = [i[0] for i in slice]
    destination = [i[1] for i in slice]
    distances = distance(origin, destination)

    for result in distances:
        df2.at[tuple(result[1].tolist()), tuple(result[0].tolist())] = result[2]
        #df2.at[str(result[1]), str(result[0])] = result[2]


    count += len(slice)
    print(count)
    time.sleep(0.08)

print(df2)
with pd.ExcelWriter(filename, engine='openpyxl', mode='a') as writer:
    df2.to_excel(writer, sheet_name="distance matrix")


