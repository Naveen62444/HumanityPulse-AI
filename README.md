# HumanityPulse AI

**Every crisis matters. Every life counts.**

I started this project with a simple question: when something serious happens somewhere, why is it still so difficult to understand what's going on and what people actually need?

Earthquakes and floods are only part of the picture. Families are also affected by conflict, displacement, food shortages, outbreaks, unrest and damaged infrastructure. The information exists in different places, but finding it, checking it and making sense of it can take time. HumanityPulse AI is my attempt to bring some of that information together without pretending that an app can replace the people responding on the ground.

## Why this project means something to me

Before I began building software projects, I was involved with NGOs, the National Service Scheme (NSS) and the Red Cross. Those experiences shaped how I think about service and responsibility. I learned that helping doesn't always begin with a big solution. Sometimes it begins with listening, paying attention and recognising that someone needs support.

When I read about a flood or a conflict, I don't just see a headline. I think about the people behind it: someone trying to contact their family, someone looking for clean water, someone trying to work out whether it is safe to leave home. I don't want to reduce those experiences to coloured dots on a map.

Later, while learning Python, AI and data science, I began asking whether I could build something useful around that concern. That's where HumanityPulse AI came from. I am still learning, and this is still a prototype. But I want to build it carefully, because information about a crisis carries real responsibility.

My hope is that one day the project can help people find clearer information and help others understand where support has been reported as needed. If it does even a small part of that well, it will be worth building.

## What you can do today

Open the Streamlit website, select **Nearby** or **Worldwide**, and explore mapped records from supported official-source feeds. London is the default location, but you can enter your own coordinates and choose a 10 to 1,000 km radius. Open an event to see its reported time, source and status.

Below the map are separate sections for developing news reports about natural disasters, conflicts, civil unrest, restrictions, food and water insecurity, public health and infrastructure problems. These are **news search results**, not independently verified warnings. They are global and are **not** placed on the local map.

If you have a trusted humanitarian situation report, paste an excerpt into the needs-review box. The app looks for a small set of phrases about water, food, shelter, medical help and power. It only suggests topics to check. It cannot confirm a shortage.

With an approved ReliefWeb application name, the website also shows recent humanitarian situation reports.

## Data sources and what they contribute

| Source | Data used | Important limits |
|---|---|---|
| [USGS](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) | Earthquake records and coordinates | Some earthquake observations are preliminary; feed is magnitude 4.5+ in the last week. |
| [GDACS](https://www.gdacs.org/) | Multi-hazard event alerts with mapped points | Not every local incident is represented. An event point is not the entire affected area. |
| [Environment Agency](https://environment.data.gov.uk/flood-monitoring/doc/reference) | England flood warning notices | England only; warnings without usable point coordinates are not mapped. Check official warning boundaries separately. |
| [GDELT](https://www.gdeltproject.org/) | Recent news indexed by crisis-related search phrases | News is not automatically verified or geocoded; results can be duplicated or irrelevant. |
| [ReliefWeb](https://reliefweb.int/) | Humanitarian situation-report titles and source links | Optional; needs an approved `RELIEFWEB_APPNAME`; reports do not automatically establish needs. |

Contains Environment Agency flood and river level data from the real-time data API (Beta). For flood safety decisions, consult the [official England flood service](https://check-for-flooding.service.gov.uk/). This application is not an emergency notification service.

## What's actually implemented in v0.6

- A Streamlit website branded HumanityPulse AI.
- Mapped official-source earthquake, multi-hazard and England flood information.
- Location-based filtering for mapped events, worldwide view, distance estimates and source links.
- Six separate GDELT news searches: natural disasters; conflict and displacement; unrest and restrictions; food and water insecurity; public health; infrastructure and environment.
- Optional ReliefWeb humanitarian report listing, restored from the earlier CrisisMap prototype.
- Humanitarian needs phrase matching for manually pasted report text.
- Cached feed requests, explicit feed-error messages and offline unit tests.

## What I have not built yet

This is important to be honest about. There is no trained crisis-classification model, independent fact-checking engine, automatic local-news geolocation, live war/riot/government-restriction official alert integration, confirmed food shortage detection, shelter database, GPS permission flow, background alerts or automatic emergency response. The map covers supported official-source feeds only. A blank map **does not** mean a place is safe.

The AI in the name describes the direction of the project, not a claim that the current application uses a trained AI model. The present needs analyser is keyword-based.

## Run it yourself

1. Download or clone the repository.
2. Install Python and run:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

3. Open `http://localhost:8501`.
4. Run `pytest -q` to check the offline tests.

The website needs internet access to retrieve current feeds. The tests do not guarantee that every remote API will respond correctly in production.

### Optional ReliefWeb setup

ReliefWeb requires an approved application name. Set `RELIEFWEB_APPNAME` as an environment variable, or as a secret in your hosting platform's configuration. Do not commit credentials to GitHub. If the value is missing, the website explains that the report section is unavailable and the other feeds continue working.

## Publish the website

Upload the extracted files to a repository named `HumanityPulse-AI`. In [Streamlit Community Cloud](https://share.streamlit.io/), select the GitHub repository, the `main` branch and `app.py` as the entrypoint. Deploy and check the app logs if any external feed fails. The site is not deployed by this ZIP alone.

## Where I want to take it next

I want to improve source verification, avoid counting the same incident multiple times, add reliable official conflict and public-health sources where their licences permit it, show documented humanitarian needs alongside response information, and eventually make regional updates accessible in more languages. Each of those needs careful testing before it can be trusted.

If you are reviewing this as a developer, I'd welcome feedback on the code, data quality and how to make the experience more useful without overstating what the information tells us.
