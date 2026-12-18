from nearby import distance_km, nearby_events
from local_floods import flood_warnings

def test_distance():
    assert distance_km(51.5074,-0.1278,51.5074,-0.1278)==0
    assert 150 < distance_km(51.5074,-0.1278,52.4862,-1.8904) < 180

def test_nearby_filter():
    events=[{'lat':51.5,'lon':-0.12,'title':'London'},{'lat':40.7,'lon':-74,'title':'NY'}]
    assert [x['title'] for x in nearby_events(events,51.5074,-0.1278,50)]==['London']

def test_flood_parser():
    data={'items':[{'@id':'1','floodArea':{'lat':51.5,'long':-0.12},'severity':'Flood Warning','severityLevel':2}, {'floodArea':{}}]}
    assert len(flood_warnings(data))==1
