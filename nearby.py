"""Distance and nearby filtering. Distances are approximate great-circle kilometres."""
from math import asin, cos, radians, sin, sqrt

def distance_km(lat1, lon1, lat2, lon2):
    a = sin(radians(lat2-lat1)/2)**2 + cos(radians(lat1))*cos(radians(lat2))*sin(radians(lon2-lon1)/2)**2
    return 6371.0088 * 2 * asin(min(1, sqrt(a)))

def nearby_events(events, lat, lon, radius_km):
    found=[]
    for event in events:
        d=distance_km(lat,lon,event['lat'],event['lon'])
        if d <= radius_km:
            found.append({**event, 'distance_km':round(d,1)})
    return sorted(found,key=lambda e:e['distance_km'])
