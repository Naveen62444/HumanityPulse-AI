"""CrisisMap live adapters. Network is used only when the user runs the app."""
from datetime import datetime, timezone
import requests

USGS='https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson'
GDACS='https://www.gdacs.org/gdacsapi/api/events/geteventlist/MAP'
GDELT='https://api.gdeltproject.org/api/v2/doc/doc'
RELIEF='https://api.reliefweb.int/v2/reports'

def get_json(url, params=None):
    r=requests.get(url,params=params,timeout=18,headers={'User-Agent':'CrisisMapAI-educational/0.1'})
    r.raise_for_status()
    return r.json()

def usgs_events(data):
    items=[]
    for f in data.get('features',[]):
        p=f.get('properties') or {}; coords=(f.get('geometry') or {}).get('coordinates') or []
        if len(coords)<2: continue
        try: mag=float(p['mag']);lon=float(coords[0]);lat=float(coords[1])
        except (ValueError,TypeError,KeyError):continue
        if not (-90<=lat<=90 and -180<=lon<=180):continue
        items.append({'id':'usgs:'+str(f.get('id')),'title':p.get('title') or 'Earthquake',
          'type':'Earthquake','level':'Unclassified','magnitude':mag,'lat':lat,'lon':lon,
          'time':datetime.fromtimestamp(p['time']/1000,timezone.utc).isoformat() if p.get('time') else '',
          'url':p.get('url',''),'source':'USGS','status':p.get('status','unknown')})
    return items

def gdacs_events(data):
    items=[]
    for f in data.get('features',[]):
        p=f.get('properties') or {}; geo=f.get('geometry') or {};coords=geo.get('coordinates') or []
        if geo.get('type')!='Point' or len(coords)<2:continue
        try:lon,lat=float(coords[0]),float(coords[1])
        except (TypeError,ValueError):continue
        if not (-90<=lat<=90 and -180<=lon<=180):continue
        level=str(p.get('alertlevel') or 'Unclassified').title()
        items.append({'id':'gdacs:'+str(f.get('id') or p.get('eventid')),
          'title':p.get('name') or p.get('eventname') or 'GDACS event',
          'type':p.get('eventtype') or 'Disaster','level':level,'magnitude':None,
          'lat':lat,'lon':lon,'time':p.get('todate') or p.get('fromdate') or '',
          'url':p.get('url') or p.get('link') or 'https://www.gdacs.org/',
          'source':'GDACS','status':'Published alert'})
    return items

def gdelt_articles(data):
    return [{'title':a.get('title','Untitled'),'url':a.get('url',''),
             'source':a.get('domain','GDELT indexed news'),'date':a.get('seendate','')}
            for a in data.get('articles',[]) if a.get('url')]

def relief_reports(data):
    result=[]
    for entry in data.get('data',[]):
        p=entry.get('fields') or {}
        result.append({'title':p.get('title','Untitled report'),
          'url':p.get('url') or p.get('url_alias') or '',
          'date':(p.get('date') or {}).get('created','') if isinstance(p.get('date'),dict) else '',
          'source':'ReliefWeb'})
    return result

# Only suggest review categories based on explicit text; never assert a shortage exists.
TERMS={'Drinking water':['drinking water','water shortage','clean water'],
       'Food':['food shortage','food assistance','food supplies'],
       'Shelter':['shelter needed','emergency shelter','temporary shelter'],
       'Medical support':['medical supplies','medical assistance','hospital shortage'],
       'Electricity':['power outage','electricity shortage']}

def possible_needs(text):
    low=text.lower()
    return [name for name,phrases in TERMS.items() if any(phrase in low for phrase in phrases)]
