from dotenv import load_dotenv
import os
import json
import requests

def distance(origi, desti):
    load_dotenv()
    api_key = os.environ.get('API_KEY')

    url = r'https://routes.googleapis.com/distanceMatrix/v2:computeRouteMatrix'

    headers = {
        'Content-Type': 'application/json',
        'X-Goog-Api-Key': api_key,
        'X-Goog-FieldMask': 'originIndex,destinationIndex,duration,distanceMeters,status,condition',
    }


    def waypoints_builder(waypoints):
        blank = []
        for (lat, long) in waypoints:
            blank.append({"waypoint": {"location": {"latLng": {"latitude": lat, "longitude": long}}}})
        return blank

    origins = waypoints_builder(origi)
    destinations = waypoints_builder(desti)

    data = {
        "origins": origins,

        "destinations": destinations,

        "travelMode": "WALK",
    }

    data_json = json.dumps(data)
    response = requests.post(url, headers=headers, data=data_json)
    response_list= json.loads(response.text)

    ret = []
    for resp in response_list:
        orig = origi[resp["originIndex"]]
        dest = desti[resp["destinationIndex"]]
        duration = float(resp["duration"][:-1])
        if duration == 0:
            dist = 0
        else:
            dist = resp["distanceMeters"]
        ret.append([orig, dest, dist])
    return ret