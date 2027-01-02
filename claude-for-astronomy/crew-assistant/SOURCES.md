# SOURCES — Ep. 24, *Bring It Aboard.*

## The short version

Every number in the reel is computed by `assets/crewq.py` and asserted by
`assets/check_crew.py`. The only cited material is what the builders of CIMON
and Callisto published about **where their processing happened**.

## Cited

**CIMON (ISS, 2018)**
- Airbus, *Crew assistant CIMON successfully completes first tasks in space*
  (Nov 2018) — the route: satellite link, Columbus Control Centre
  (Oberpfaffenhofen), BIOTESC ground station Lucerne, IBM Cloud Frankfurt.
  https://www.airbus.com/en/newsroom/press-releases/2018-11-crew-assistant-cimon-successfully-completes-first-tasks-in-space
- Space.com, *AI Robot CIMON Debuts at International Space Station* — "CIMON
  does not process commands on board."
  https://www.space.com/42574-ai-robot-cimon-space-station-experiment.html
- DLR news, 16 Nov 2018 — first session with Alexander Gerst.
  https://www.dlr.de/en/latest/news/2018/4/20181116_cimon-alexander-gerst-iss
- IBM newsroom, *CIMON gets started as first AI-powered astronaut assistant.*
  https://newsroom.ibm.com/CIMON-Gets-Started-as-First-AI-Powered-Astronaut-Assistant

**Callisto (Artemis I, 2022)**
- Lockheed Martin, Callisto capability page — Alexa working without an
  internet connection; Webex over NASA's Deep Space Network.
  https://www.lockheedmartin.com/en-us/capabilities/space/callisto.html
- Lockheed Martin / Amazon / Cisco press release, 5 Jan 2022.
  https://news.lockheedmartin.com/2022-01-05-Lockheed-Martin,-Amazon-and-Cisco-to-Bring-Voice-Technology-and-Video-Collaboration-to-the-Moon
- NASA, *Callisto technology demonstration to fly aboard Orion for Artemis I.*
  https://nasa.gov/feature/callisto-technology-demonstration-to-fly-aboard-orion-for-artemis-i

## Standard physical values (not cited to a single source)

Speed of light 299,792.458 km/s (exact, SI). Geostationary altitude 35,786
km. Mean Earth–Moon distance 384,400 km. Earth–Mars distance 54.6 million km
at the closest possible approach and about 401 million km near conjunction.

## Assumptions — stated, not sourced

| Input | Value | Status |
|---|---|---|
| Questions in a crew day, n | 20 | **Assumption**, shown on screen |
| Share that are lookups, f | 0.9 | **Assumption**, shown on screen |
| Assistant answer time, t_a | 15 s | **Assumption**, shown on screen |
| Ground turnaround, T | 5 min | **Assumption**, shown on screen |

`check_crew.py` C9 shows the conclusions hold over 100 combinations of these.

## Voice

Kokoro `af_bella`, a deliberate, recorded deviation from the channels table's
`am_onyx` for series continuity (Eps. 06–23). CIMON is given its spoken form,
like the name Simon, by a pronunciation entry in the beat sheet.

## Logos

None of the companies involved has a mark in `icons/logos/`, so no beat
refers visually to a company (LOGO LAW); names appear only in narration and
in the citation line.
