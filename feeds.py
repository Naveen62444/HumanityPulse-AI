"""Public data adapters. News is unverified context, not an official warning."""
import requests
from datetime import datetime, timezone
from math import radians, sin, cos, asin, sqrt

USGS='https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson'
GDACS='https://www.gdacs.org/gdacsapi/api/events/geteventlist/MAP'
FLOODS='https://environment.data.gov.uk/flood-monitoring/id/floods'
GDELT='https://api.gdeltproject.org/api/v2/doc/doc'
CATEGORIES={
 'Natural disasters':'(earthquake OR tsunami OR flood OR wildfire OR hurricane OR cyclone OR drought OR volcano OR landslide)',
 'Conflict & displacement':'(war OR armed conflict OR displacement OR refugee crisis)',
 'Civil unrest & restrictions':'(riot OR civil unrest OR curfew OR lockdown OR evacuation order)',
 'Food & water insecurity':'(food shortage OR famine OR food insecurity OR water shortage)',
 'Public health':'(outbreak OR epidemic OR pandemic OR public health emergency)',
 'Infrastructure & environment':'(power outage OR infrastructure collapse OR chemical spill OR water contamination)',
}

def get_json(url,params=None):
    response=requests.get(url,params=params,timeout=18,headers={'User-Agent':'HumanityPulseAI-portfolio/0.5'})
    response.raise_for_status()
    return response.json()

def point(lon,lat):
    try:
        lon=float(lon);lat=float(lat)
        if -180<=lon<=180 and -90<=lat<=90:return lat,lon
    except (ValueError,TypeError):pass
    return None

def usgs(data):
    result=[]
    for f in data.get('features',[]):
        p=f.get('properties') or {};c=(f.get('geometry') or {}).get('coordinates') or []
        pos=point(c[0],c[1]) if len(c)>1 else None
        if not pos:continue
        result.append({'title':p.get('title') or 'Earthquake','category':'Natural disasters','type':'Earthquake','lat':pos[0],'lon':pos[1], 'source':'USGS', 'status':'Earthquake record', 'date':datetime.fromtimestamp(p['time']/1000,timezone.utc).isoformat() if p.get('time') else '', 'url':p.get('url','')})
    return result

def gdacs(data):
    result=[]
    for f in data.get('features',[]):
        p=f.get('properties') or {};g=f.get('geometry') or {};c=g.get('coordinates') or []
        if g.get('type')!='Point' or len(c)<2:continue
        pos=point(c[0],c[1]);
        if not pos:continue
        result.append({'title':p.get('name') or p.get('eventname') or 'Disaster alert','category':'Natural disasters','type':p.get('eventtype') or 'Disaster','lat':pos[0],'lon':pos[1],'source':'GDACS','status':str(p.get('alertlevel') or 'Published alert'),'date':p.get('todate') or p.get('fromdate') or '', 'url':p.get('url') or 'https://www.gdacs.org/'})
    return result

def floods(data):
    result=[]
    for f in data.get('items',[]):
        area=f.get('floodArea') or {};pos=point(area.get('long'),area.get('lat'))
        if not pos:continue
        result.append({'title':f.get('description') or 'Flood warning','category':'Natural disasters','type':'Flood warning','lat':pos[0],'lon':pos[1],'source':'Environment Agency (England)','status':f.get('severity') or 'Published notice','date':f.get('timeMessageChanged') or f.get('timeRaised') or '', 'url':'https://check-for-flooding.service.gov.uk/'})
    return result

def news(data):
    return [{'title':a.get('title') or 'Untitled','url':a['url'],'source':a.get('domain') or 'GDELT-indexed publisher','date':a.get('seendate') or ''} for a in data.get('articles',[]) if a.get('url')]

def km(a,b,c,d):
    x=sin(radians(c-a)/2)**2+cos(radians(a))*cos(radians(c))*sin(radians(d-b)/2)**2
    return 12742.0176*asin(min(1,sqrt(x)))

def nearby(events,lat,lon,radius):
    return sorted([{**e,'distance_km':round(km(lat,lon,e['lat'],e['lon']),1)} for e in events if km(lat,lon,e['lat'],e['lon'])<=radius],key=lambda e:e['distance_km'])

NEEDS={'Water':['drinking water','water shortage','clean water'], 'Food':['food shortage','food assistance','food insecurity'], 'Shelter':['shelter needed','emergency shelter','temporary shelter'], 'Medical':['medical supplies','medical assistance'], 'Power':['power outage','electricity shortage']}
def needs(text):
    t=text.lower()
    return [k for k,words in NEEDS.items() if any(w in t for w in words)]
