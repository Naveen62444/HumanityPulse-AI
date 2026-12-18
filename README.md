# 🌍 CrisisMap AI

**Disaster awareness, official-source mapping, recent news and humanitarian needs review.**

CrisisMap AI is a Streamlit research prototype that retrieves live earthquake records from USGS, multi-hazard alerts from GDACS, disaster-related news links from GDELT and, when configured, humanitarian reports from ReliefWeb. It displays point locations, source links, timestamps and user-selectable alert filters.

**Not an emergency service:** News is not a verified alert. Point locations are not affected-area boundaries. Reported needs must be confirmed by trusted humanitarian sources. The app does not predict shortages, dispatch aid, send background notifications or replace local emergency instructions.

## Why I Started CrisisMap AI ❤️

Some projects begin with a technical challenge. **CrisisMap AI began with something much more personal to me.**

Before I started exploring how to build applications with AI and data science, I had the opportunity to be involved with NGOs, the National Service Scheme (NSS), and the Red Cross. That part of my life has stayed with me. It helped me understand that helping people is not always about doing something extraordinary. Sometimes, it starts with being present, listening, and recognising that someone needs support.

When I think about a disaster, I don't just think about a location on a map or a headline on the news. I think about the people behind those updates: families trying to understand what is happening, communities facing uncertainty, and people working hard to get help where it is needed. Information might seem like a small thing, but at a difficult moment, knowing what is happening and where to turn can mean so much.

That thought became the starting point for CrisisMap AI. I wanted to bring my humanitarian background together with my growing skills in Python, artificial intelligence, and data science to build something with a purpose beyond simply demonstrating code.

My vision is a platform that brings disaster alerts, reliable updates, affected locations, and reported humanitarian needs into one place. I want it to help people see not only **where a crisis is happening**, but also **what people are going through and what help has been reported as needed**.

I know technology cannot take away the pain of a disaster, and an application alone cannot solve a humanitarian crisis. But I believe it can play a small part in making important information easier to find, understand, and act on responsibly.

**If this project can one day help someone find clearer information, or help a person trying to support an affected community understand where assistance is needed, then building it will have meant something to me.**

CrisisMap AI is still an early-stage project. The current prototype brings together source-linked disaster feeds and news, with basic keyword-based review of needs mentioned in reports. The larger humanitarian vision is what I am working towards, not a claim about what the application can already do.

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501`. Internet access is required for live feeds. USGS, GDACS and GDELT do not need API keys for these endpoints. ReliefWeb requires an approved appname; set `RELIEFWEB_APPNAME` in your environment after approval. Do not commit secrets or credentials.

## Features in this version
- USGS magnitude 4.5+ past-week earthquakes plotted on a map.
- GDACS multi-hazard point alerts (where Point geometry is provided).
- Recent GDELT disaster news headlines with links, explicitly marked as unverified context.
- Optional ReliefWeb humanitarian report links.
- Manual needs phrase review for water, food, shelter, medical supplies and electricity. **This is keyword matching, not AI-based confirmation.**
- Magnitude-based on-page alerts, refresh button and 10–30 minute cache durations.
- Graceful feed errors without fabricated live events.
- Offline unit tests using small explicitly constructed test fixtures.

## Files
- `app.py`: Streamlit UI and caching.
- `feeds.py`: feed adapters, parsing, basic validation and needs phrase matching.
- `test_feeds.py`: offline tests.
- `requirements.txt`: dependencies.

## How it works
1. Streamlit starts and requests source data through cached adapter functions.
2. `requests.get(..., timeout=18)` retrieves JSON from each public endpoint.
3. `usgs_events` and `gdacs_events` normalise events into consistent dictionaries, validating coordinates.
4. `st.map` plots event point coordinates; expanding an item reveals original source links.
5. `gdelt_articles` lists recent indexed news headlines, not official warnings.
6. `relief_reports` shows situation-report links if an approved ReliefWeb appname is configured.
7. `possible_needs` searches a **user-pasted report excerpt** for specific phrases and suggests categories to verify.
8. The magnitude slider filters currently fetched USGS records for an on-page alert; no persistent alert service is running.

## Tests

```bash
pytest -q
```

## Next development milestones
- [ ] Country/region subscriptions and persistent alert notifications (email/push) with deduplication.
- [ ] Authoritative country-specific warning feeds and CAP integration.
- [ ] GeoJSON polygons for affected-area boundaries where source data supports them.
- [ ] Verified needs extraction with source citations and human review.
- [ ] Search, event timeline, source confidence and incident grouping.
- [ ] Database, authentication, rate limiting, monitoring and deployment.

## Sources and access
- [USGS GeoJSON feeds](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php)
- [GDACS API quick start](https://data.gdacs.org/Documents/2025/GDACS_API_quickstart_v1.pdf)
- [GDACS Swagger](https://www.gdacs.org/gdacsapi/swagger/index.html)
- [ReliefWeb API](https://apidoc.reliefweb.int/)
- [GDELT DOC API](https://blog.gdeltproject.org/gdelt-doc-2-0-api-debuts/)

## Safety and reliability
Always show source, event time and retrieval time. Avoid treating headlines as independently verified facts. Never infer resource shortages from magnitude or alert level. Follow local official emergency instructions and verify data before operational decisions. Feed schemas, availability, quotas and licensing can change.

## License
MIT for original project code; third-party data retain their original terms.

## v0.4: Near Me website mode

The Streamlit application now has a **Near me** sidebar. It starts at central London (51.5074, -0.1278); users can set their own latitude and longitude and a radius from 10 to 1,000 km. Choose **Nearby** or **Worldwide**. Mapped USGS earthquakes, GDACS events and England Environment Agency flood notices are filtered by approximate great-circle distance and displayed with source links and timestamps. The map pin represents an event or flood-area reference point, **not the affected boundary**. A warning area can intersect your location even if its point falls outside the radius, so always check official warnings directly.

The news feed remains **global**; its headlines are not automatically geolocated. This app does not yet show every nearby event, road closure, crime, weather warning, local incident or available shelter. It does not collect browser GPS or send background alerts. If no events appear, that does not establish safety.

**England flood data:** Environment Agency real-time flood monitoring API (Beta), https://environment.data.gov.uk/flood-monitoring/doc/reference . Contains Environment Agency flood and river level data from the real-time data API (Beta). This feed is not suitable as a sole safety-critical warning channel. Consult https://check-for-flooding.service.gov.uk/ for authoritative flood guidance.

To run: `pip install -r requirements.txt` then `streamlit run app.py`. To test: `pytest -q`. Internet access is needed for live feeds. To deploy publicly, use Streamlit Community Cloud or a host capable of running Streamlit; do not commit secrets or API credentials.
