"""HumanityPulse AI: source-linked global crisis awareness dashboard."""
import os
from datetime import datetime, timezone
from reliefweb import fetch_reports
import pandas as pd
import streamlit as st
from feeds import USGS,GDACS,FLOODS,GDELT,CATEGORIES,get_json,usgs,gdacs,floods,news,nearby,needs
st.set_page_config(page_title='HumanityPulse AI',page_icon='🌍',layout='wide')
st.title('🌍 HumanityPulse AI')
st.caption('A clearer picture when the world feels uncertain.')
st.markdown('**Every Crisis Matters. Every Life Counts.**')
st.info('Information awareness prototype, not an emergency service. News reports are not official alerts; confirm instructions with local authorities.')

@st.cache_data(ttl=600,show_spinner=False)
def official_events():
    results=[];errors=[]
    for label,url,parse in [('USGS',USGS,usgs),('GDACS',GDACS,gdacs),('Environment Agency',FLOODS,floods)]:
        try:results.extend(parse(get_json(url)))
        except Exception as exc:errors.append(f'{label} unavailable ({type(exc).__name__})')
    return results,errors

@st.cache_data(ttl=900,show_spinner=False)
def category_news(category):
    return news(get_json(GDELT,{'query':CATEGORIES[category],'mode':'artlist','format':'json','timespan':'24h','maxrecords':35}))

st.sidebar.header('📍 Location and filters')
lat=st.sidebar.number_input('Latitude',min_value=-90.0,max_value=90.0,value=51.5074,format='%.4f')
lon=st.sidebar.number_input('Longitude',min_value=-180.0,max_value=180.0,value=-0.1278,format='%.4f')
radius=st.sidebar.slider('Radius (km)',10,1000,100,10)
view=st.sidebar.radio('Map scope',['Nearby','Worldwide'])
selected=st.sidebar.multiselect('Crisis topics',list(CATEGORIES),default=list(CATEGORIES))
if st.sidebar.button('Refresh feeds'):st.cache_data.clear()

st.header('What is happening on the map?')
events,errors=official_events()
for error in errors:st.warning(error)
shown=[e for e in events if e['category'] in selected]
if view=='Nearby':shown=nearby(shown,lat,lon,radius)
a,b=st.columns(2)
a.metric('Mapped events in selected view',len(shown))
b.metric('Feed issues',len(errors))
if shown:
    st.map(pd.DataFrame(shown)[['lat','lon']])
    for event in shown[:100]:
        with st.expander(f"{event['source']} · {event['title']}"):
            st.write('Category:',event['category'],'| Type:',event['type'])
            st.write('Status:',event['status'],'| Time:',event['date'] or 'Not provided')
            if 'distance_km' in event:st.write('Approximate distance:',event['distance_km'],'km')
            if event['url']:st.link_button('Original source',event['url'])
else:st.info('No matching mapped reports returned. This does not mean the area is safe.')
st.caption('Pins are event/reference points, not affected-area boundaries. Flood data covers England only. No browser GPS is collected.')

st.header('Beyond natural disasters: what is being reported?')
st.caption('News indexed by GDELT. Topic matching is query-based, not verified event classification. Articles are global, not distance-filtered, and may duplicate or misclassify stories.')
for category in selected:
    with st.expander(f'📰 {category}',expanded=(category==selected[0] if selected else False)):
        try:
            articles=category_news(category)
            if not articles:st.write('No matching reports returned in the selected feed window.')
            for item in articles[:20]:
                st.markdown(f"- [{item['title']}]({item['url']}) · {item['source']} · {item['date']}")
        except Exception as exc:st.warning(f'Feed unavailable ({type(exc).__name__})')

st.header('Humanitarian situation reports')
appname=os.getenv('RELIEFWEB_APPNAME','').strip()
if not appname:
    st.info('ReliefWeb is optional. Set an approved RELIEFWEB_APPNAME in your deployment secrets to show humanitarian reports.')
else:
    @st.cache_data(ttl=1800,show_spinner=False)
    def load_reliefweb(name): return fetch_reports(name)
    try:
        reports=load_reliefweb(appname)
        if not reports:st.write('No reports returned.')
        for r in reports[:30]:
            if r['url']:st.markdown(f"- [{r['title']}]({r['url']}) · {r['date']}")
            else:st.write(r['title'])
    except Exception as exc:st.warning(f'ReliefWeb reports unavailable ({type(exc).__name__})')

st.header('What help is being mentioned?')
st.caption('Paste a trusted report excerpt. Keyword matches are only review prompts, not evidence that a shortage exists.')
text=st.text_area('Situation report text')
if text:
    found=needs(text)
    st.write('Topics mentioned:',', '.join(found) if found else 'None of the supported phrases detected')
st.caption('Updated view: '+datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')+' | Contains Environment Agency flood and river level data from the real-time data API (Beta). Always check official safety advice.')
