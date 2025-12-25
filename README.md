# Kīlauea Trip Planner (Streamlit) — English / 中文

## What’s new (v7)
Live Pulse now uses a simple, user-friendly **Tilt + Seismic + Confirm** rule to produce a nightly recommendation:
- **Seismic:** public USGS earthquake catalog (near real-time; minutes to tens of minutes delay)
- **Tilt:** enter trend (↑/→/↓) for 24h and 6h (trend-based, not a “magic number”)
- **Confirm:** one-tap links to official updates, webcams, park alerts, weather

## Run locally
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy to Streamlit Community Cloud
Upload these to the repo root:
- streamlit_app.py
- planner.py
- live_data.py
- config.py
- requirements.txt

Then deploy with main file path: `streamlit_app.py`.

## Language
Use the sidebar dropdown to switch between **English** and **中文** (one language at a time).
