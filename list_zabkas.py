import requests
import os
from dotenv import load_dotenv
import json
import pandas as pd
import numpy as np


low_big = [50.00885766661498, 19.85222956495276]

high_big = [50.11398287122147, 20.02338616005896]

def main(low, high):
    load_dotenv()
    api_key = os.environ.get('API_KEY')

    url = r'https://places.googleapis.com/v1/places:searchText'
    headers = {
        'Content-Type': 'application/json',
        'X-Goog-Api-Key': api_key,
        'X-Goog-FieldMask': 'places.displayName,places.id,places.googleMapsUri,places.location,nextPageToken',
    }

    data = '{"textQuery" : "zabka store", "locationRestriction": {"rectangle": {"low": {"latitude": '
    data = data + str(low[0]) + ', "longitude": '
    data= data + str(low[1]) + '}, "high": {"latitude": '
    data = data + str(high[0]) + ', "longitude": '
    data = data + str(high[1]) + '}}}}'



    response = requests.post(url, headers=headers, data=data)
    try:
        print(len(response.json()["places"]))
        text_data = response.text
        json_dict = json.loads(text_data)
        df = pd.DataFrame.from_dict(json_dict["places"])
    except KeyError:
        print("NONE")
        df = pd.DataFrame([])





    try:
        token = response.json()["nextPageToken"]
    except KeyError:
        token = ""


    def get_next_pages(token):

        data_token = data[:-1] + "," + "pageToken: " '"' + token + '"' + "}"
        response = requests.post(url, headers=headers, data=data_token)

        print(len(response.json()["places"]))
        text_data = response.text
        json_dict = json.loads(text_data)
        df_new = pd.DataFrame.from_dict(json_dict["places"])
        try:
            token_new = response.json()["nextPageToken"]
        except KeyError:
            token_new = ""

        return token_new, df_new

    while len(token)>0:
        ret = get_next_pages(token)
        token = ret[0]
        df = pd.concat([df, ret[1]])

    return df


slices = 9
lat_slices = np.linspace(low_big[0], high_big[0], slices)
long_slices = np.linspace(low_big[1], high_big[1], slices)

output = pd.DataFrame([])
for i in range(slices - 1):
    for j in range(slices - 1):
        res = main([lat_slices[i], long_slices[j]], [lat_slices[i + 1], long_slices[j + 1]])
        output = pd.concat([output, res])
        print("\n")

output.to_excel("list_zabkas_raw.xlsx")