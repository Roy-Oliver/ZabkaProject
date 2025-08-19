import pandas as pd
from geopy.distance import great_circle

dataframe = pd.read_excel('3. list_zabkas (remove less than 100 m).xlsx')

blank = []
for index1, row1 in dataframe.iterrows():
    for index2, row2 in dataframe.iterrows():
        if index2 <= index1:
            continue
        else:
            coords1 = (row1["lat"], row1["long"])
            coords2 = (row2["lat"], row2["long"])
            dist = great_circle(coords1, coords2).m
            if dist < 100:
                blank.append([row1["index"], row1["googleMapsUri"], row2["index"], row2["googleMapsUri"]])

df = pd.DataFrame(blank, columns=["Index 1", "LINK", "Index 2", "LINK"])
df.to_excel("check3.xlsx")