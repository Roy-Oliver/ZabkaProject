from geopy.distance import great_circle

import pandas as pd
from geopy.distance import great_circle

dataframe = pd.read_excel('3. list_zabkas (remove less than 100 m).xlsx')

blank = []
for index, row in dataframe.iterrows():
    lat = row["lat"]
    long = row["long"]
    city_center = (50.061695862459764, 19.937343162509418)
    dist = great_circle((lat, long), city_center).km
    if dist <= 2:
        row["distance"] = dist
        blank.append(row)

df = pd.DataFrame(blank)
df.to_excel("Less than 2 km.xlsx")