"""CrisisMap AI: official disaster feeds and contextual news, not an emergency service."""
import os
from datetime import datetime,timezone
import pandas as pd
import streamlit as st
from feeds import (USGS,GDACS,GDELT,RELIEF,get_json,usgs_events,gdacs_events,
                   gdelt_articles,relief_reports,possible_needs)

st.set_page_config(page_title='CrisisMap AI',page_icon='🌍',layout='wide')
st.title('🌍 CrisisMap AI')
st.caption('Live disaster awareness, source-linked reporting and humanitarian needs review. Not an emergency warning service.')

@st.cache_data(ttl=600,show_spinner=False)
def load_usgs(): return usgs_events(get_json(USGS))
@st.cache_data(ttl=900,show_spinner=False)
def load_gdacs(): return gdacs_events(get_json(GDACS))
@st.cache_data(ttl=900,show_spinner=False)
def load_news():
    return gdelt_articles(get_json(GDELT,{'query':'(earthquake OR flood OR wildfire OR cyclone OR hurricane OR disaster)',
                                         'mode':'artlist','format':'json','timespan':'24h','maxrecords':40}))
@st.cache_data(ttl=1800,show_spinner=False)
def load_relief(appname):
    return relief_reports(get_json(RELIEF,{'appname':appname,'limit':20,'profile':'list','sort[]':'date:desc'}))

from nearby import nearby_events
from local_floods import FLOODS_URL, flood_warnings

@st.cache_data(ttl=300, show_spinner=False)
def load_floods(): return flood_warnings(get_json(FLOODS_URL))

st.sidebar.header('📍 Near me')
st.sidebar.caption('Default: central London. Change the coordinates to your area. Your location is not automatically collected.')
lat=st.sidebar.number_input('Latitude', min_value=-90.0,max_value=90.0,value=51.5074,format='%.4f')
lon=st.sidebar.number_input('Longitude', min_value=-180.0,max_value=180.0,value=-0.1278,format='%.4f')
radius=st.sidebar.slider('Search radius (km)',10,1000,100,10)
view=st.sidebar.radio('Map view',['Nearby','Worldwide'],horizontal=True)
st.sidebar.caption('Near me filters mapped event points. It is not a full list of every local emergency or news story.')

if st.button('Refresh available feeds'):
    st.cache_data.clear()

feeds=[]; errors=[]
for label,fn in [('USGS earthquakes',load_usgs),('GDACS multi-hazard',load_gdacs)]:
    try: feeds.extend(fn())
    except Exception as e:errors.append(f'{label} unavailable: {type(e).__name__}')

try:
    feeds.extend(load_floods())
except Exception as e:
    errors.append(f'Environment Agency flood warnings unavailable: {type(e).__name__}')

st.subheader('Disaster events and nearby alerts')
st.caption('USGS earthquake records include automatic preliminary observations; GDACS alert levels are impact classifications. Neither implies confirmed humanitarian shortages.')
if errors:
    for err in errors:st.warning(err)
if feeds:
    kinds=sorted({x['type'] for x in feeds})
    selected=st.multiselect('Filter event types',kinds,default=kinds)
    events=[x for x in feeds if x['type'] in selected]
    if view=='Nearby':
        events=nearby_events(events,lat,lon,radius)
    st.caption(f'Viewing {view.lower()} events' + (f' within {radius} km of ({lat:.4f}, {lon:.4f})' if view=='Nearby' else ''))
    st.metric('Events displayed',len(events))
    if events:
        st.map(pd.DataFrame(events)[['lat','lon']],size=45)
    else:
        st.info('No matching mapped events in this area from the connected feeds. This does not mean the area is safe.')
    for event in events[:60]:
        with st.expander(f"{event['source']} | {event['title']} | {event['level']}"):
            st.write('Event type:',event['type'],'| Updated/event time:',event['time'] or 'Not supplied')
            st.write('Source status:',event['status'])
            if 'distance_km' in event: st.write('Approximate distance from selected location:',event['distance_km'],'km')
            if event['url']:st.markdown(f"[Open original source]({event['url']})")
            st.info('Affected-area boundaries and actual resource needs are not inferred from a point marker.')
else:
    st.info('No live event data available. Check the network and refresh. No sample events are presented as live.')

st.subheader('Recent disaster-related news (context, not verified alerts)')
st.caption('News is a global feed and is NOT filtered by distance; article locations are not geocoded.')
try:
    news=load_news()
    for a in news[:25]:
        st.markdown(f"- [{a['title']}]({a['url']}) · {a['source']} · {a['date']}")
    if not news:st.info('No matching news returned.')
except Exception as e:st.warning(f'News feed unavailable: {type(e).__name__}')

st.subheader('Humanitarian situation reports')
appname=os.getenv('RELIEFWEB_APPNAME','').strip()
if not appname:
    st.info('ReliefWeb requires an approved appname. Set RELIEFWEB_APPNAME in your environment to enable its report feed.')
else:
    try:
        reports=load_relief(appname)
        for r in reports:
            st.markdown(f"- [{r['title']}]({r['url']}) · {r['date']}") if r['url'] else st.write(r['title'])
    except Exception as e:st.warning(f'ReliefWeb unavailable: {type(e).__name__}')

st.subheader('Needs review assistant')
st.caption('Paste a verified situation-report excerpt. This keyword-based prototype flags topics for human review; it does not establish a shortage or request supplies.')
report=st.text_area('Situation report excerpt',height=110)
if report.strip():
    tags=possible_needs(report)
    if tags:st.warning('Potential needs mentioned for verification: '+', '.join(tags))
    else:st.info('No predefined needs phrases found. This does not mean assistance is unnecessary.')

st.subheader('Local alert preferences')
threshold=st.slider('Notify on USGS magnitude at or above',4.5,8.0,6.0,0.1)
matching=[e for e in feeds if e['source']=='USGS' and e['magnitude'] is not None and e['magnitude']>=threshold]
if matching:
    st.error(f'{len(matching)} currently fetched earthquake record(s) meet your chosen threshold. Check source links and timestamps.')
else:st.success('No currently fetched USGS events meet this filter, or the feed is unavailable.')
st.caption('Alerts appear only while this page is open/refreshed. No background notifications, SMS, push alerts or continuous monitoring are implemented.')
st.caption('Data retrieved: '+datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')+' | Data sources: USGS, GDACS, Environment Agency (England), GDELT; optional ReliefWeb.')

st.caption('Contains Environment Agency flood and river level data from the real-time data API (Beta). This data may not be suitable for safety-critical decisions. For UK emergencies follow official local advice.')
