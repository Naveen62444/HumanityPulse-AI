from feeds import point,usgs,gdacs,floods,news,km,nearby,needs,CATEGORIES

def test_points():
    assert point(-0.1,51.5)==(51.5,-0.1)
    assert point(300,0) is None

def test_usgs():
    d={'features':[{'geometry':{'coordinates':[-0.1,51.5]},'properties':{'title':'Example','time':1000}}]}
    assert usgs(d)[0]['title']=='Example'

def test_gdacs():
    assert len(gdacs({'features':[{'geometry':{'type':'Point','coordinates':[0,0]},'properties':{'name':'Example'}}]}))==1

def test_floods():
    assert len(floods({'items':[{'floodArea':{'lat':51.5,'long':-0.1}},{'floodArea':{}}]}))==1

def test_news():
    assert len(news({'articles':[{'url':'https://example.org','title':'Test'}]}))==1

def test_nearby():
    e=[{'lat':51.5,'lon':-0.1},{'lat':40,'lon':-74}]
    assert len(nearby(e,51.5,-0.1,50))==1
    assert km(51.5,-0.1,51.5,-0.1)==0

def test_needs():
    assert needs('There is a drinking water shortage')==['Water']

def test_categories():
    assert len(CATEGORIES)==6

from reliefweb import parse_reports

def test_reliefweb():
    data={'data':[{'fields':{'title':'Situation update','url':'https://example.org/report','date':{'created':'2026-01-01'}}}]}
    assert parse_reports(data)[0]['title']=='Situation update'

def test_reliefweb_empty():
    assert parse_reports({'data':[]})==[]
