"""Environment Agency flood warnings: England only; locations are approximate warning-area points."""
from nearby import nearby_events
FLOODS_URL='https://environment.data.gov.uk/flood-monitoring/id/floods'

def flood_warnings(data):
    events=[]
    for item in data.get('items',[]):
        area=item.get('floodArea') or {}
        try:
            lat=float(area['lat']); lon=float(area['long'])
        except (KeyError,TypeError,ValueError):
            continue
        if not (-90 <= lat <= 90 and -180 <= lon <= 180): continue
        events.append({'id':'ea:'+str(item.get('@id','')),'title':item.get('message') or item.get('description') or 'Flood warning',
          'type':'Flood warning','level':str(item.get('severityLevel','Unknown')),
          'lat':lat,'lon':lon,'time':item.get('timeMessageChanged') or item.get('timeRaised') or '',
          'url':item.get('floodArea',{}).get('fwdCode') and 'https://check-for-flooding.service.gov.uk/' or 'https://check-for-flooding.service.gov.uk/',
          'source':'Environment Agency','status':item.get('severity','Published flood notice')})
    return events
