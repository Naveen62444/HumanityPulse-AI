from feeds import usgs_events,gdacs_events,gdelt_articles,possible_needs,relief_reports

def test_usgs():
    data={'features':[{'id':'x','properties':{'mag':5.1,'title':'Test quake','time':1000,'url':'https://example.org','status':'automatic'},'geometry':{'coordinates':[10,20,5]}}]}
    assert usgs_events(data)[0]['lat']==20
    assert usgs_events(data)[0]['level']=='Unclassified'

def test_gdacs():
    data={'features':[{'id':'a','properties':{'alertlevel':'Orange','eventtype':'FL','name':'Flood'},'geometry':{'type':'Point','coordinates':[10,20]}}]}
    assert gdacs_events(data)[0]['level']=='Orange'

def test_news():
    assert gdelt_articles({'articles':[{'title':'Story','url':'https://example.org'}]})[0]['title']=='Story'

def test_needs_not_invented():
    assert possible_needs('A water shortage has been reported')==['Drinking water']
    assert possible_needs('The road is open')==[]

def test_relief():
    assert relief_reports({'data':[{'fields':{'title':'Situation update','date':{'created':'2026-01-01'}}}]})[0]['title']=='Situation update'
