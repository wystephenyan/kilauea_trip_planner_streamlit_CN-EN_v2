import datetime
import requests

USGS_EQ_API = "https://earthquake.usgs.gov/fdsnws/event/1/query"

# Official links (display + user confirmation layer)
USGS_KILAUEA_UPDATES = "https://www.usgs.gov/volcanoes/kilauea/volcano-updates"
USGS_VNS = "https://volcanoes.usgs.gov/vns2/"

# Helpful confirm links (web pages; keep as simple pointers)
WEBCAMS_LINK = "https://www.nps.gov/havo/learn/photosmultimedia/webcams.htm"
NPS_ALERTS_LINK = "https://www.nps.gov/havo/planyourvisit/conditions.htm"
WEATHER_LINK = "https://forecast.weather.gov/MapClick.php?lat=19.7202&lon=-155.0849"  # Hilo-ish

def _fetch_eq_geojson(lat, lon, radius_km, start_dt, end_dt):
    params = {
        "format": "geojson",
        "starttime": start_dt.strftime("%Y-%m-%dT%H:%M:%S"),
        "endtime": end_dt.strftime("%Y-%m-%dT%H:%M:%S"),
        "latitude": lat,
        "longitude": lon,
        "maxradiuskm": radius_km,
        "orderby": "time",
    }
    r = requests.get(USGS_EQ_API, params=params, timeout=25)
    r.raise_for_status()
    return r.json()

def _eq_count_and_mmax(data):
    feats = data.get("features", [])
    mags = [f.get("properties", {}).get("mag") for f in feats]
    mags = [m for m in mags if isinstance(m, (int, float))]
    return len(feats), (max(mags) if mags else None)

def _rate_per_hour(eq_count, hours):
    return float(eq_count) / max(float(hours), 1.0)

def classify_seismic(rate_6h, rate_7d, mmax_6h):
    ratio = rate_6h / max(rate_7d, 1e-9)
    if ratio >= 4.0 or (mmax_6h is not None and mmax_6h >= 3.5):
        return "red", ratio
    if ratio >= 2.0 or (mmax_6h is not None and mmax_6h >= 2.5):
        return "yellow", ratio
    return "green", ratio

def get_seismic_summary(lat, lon, radius_km=20, display_hours=24):
    now = datetime.datetime.utcnow()

    # Display window
    start_display = now - datetime.timedelta(hours=float(display_hours))
    data_disp = _fetch_eq_geojson(lat, lon, radius_km, start_display, now)
    c_disp, mmax_disp = _eq_count_and_mmax(data_disp)

    # 6h window
    start_6h = now - datetime.timedelta(hours=6)
    data_6h = _fetch_eq_geojson(lat, lon, radius_km, start_6h, now)
    c_6h, mmax_6h = _eq_count_and_mmax(data_6h)

    # 7d baseline
    start_7d = now - datetime.timedelta(days=7)
    data_7d = _fetch_eq_geojson(lat, lon, radius_km, start_7d, now)
    c_7d, _ = _eq_count_and_mmax(data_7d)

    rate_6h = _rate_per_hour(c_6h, 6)
    rate_7d = _rate_per_hour(c_7d, 24*7)

    level, ratio = classify_seismic(rate_6h, rate_7d, mmax_6h)

    explain = f"6h vs 7d baseline: {ratio:.2f}x; last 6h max M = {mmax_6h if mmax_6h is not None else '—'} (UTC)."
    if level == "green":
        explain += " Activity looks near baseline."
    elif level == "yellow":
        explain += " Activity looks elevated—watch closely."
    else:
        explain += " Activity looks strongly elevated—check official updates/webcams."

    return {
        "asof_utc": now.strftime("%Y-%m-%d %H:%M UTC"),
        "eq_count_display": c_disp,
        "mmax_display": (float(mmax_disp) if mmax_disp is not None else None),
        "rate_6h": float(rate_6h),
        "rate_7d": float(rate_7d),
        "ratio_6h_7d": float(ratio),
        "level": level,
        "explain": explain,
    }

def classify_tilt(trend_24h: str, trend_6h: str, lang: str = "en"):
    if trend_24h == "↑" and trend_6h == "↑":
        return ("red", "24小时与近6小时都在上升：通胀增强（更像在“憋劲儿”）。") if lang == "zh" else ("red", "Both 24h and 6h are rising: inflation looks strengthening.")
    if trend_24h == "↑":
        return ("yellow", "24小时在上升，但近6小时没有加速：可能在累积，但信号不算强。") if lang == "zh" else ("yellow", "24h rising but 6h not accelerating: building pressure, moderate signal.")
    return ("green", "24小时稳定或下降：倾斜信号偏弱（可能在稳定/泄压）。") if lang == "zh" else ("green", "24h stable or falling: tilt signal looks weak/stable.")

def explain_reco(tilt_level: str, seismic_level: str, lang: str = "en") -> str:
    if lang == "zh":
        return "\n".join([
            f"- 倾斜（Tilt）：{tilt_level}（趋势输入）",
            f"- 地震（Seismic）：{seismic_level}（USGS 近6小时 vs 7天基线）",
            "- 规则：只有当 **倾斜 + 地震** 同向增强时，才更值得优先考虑；最后必须用官方更新/摄像头/开放情况确认。",
            "- 这不是预测喷发时间，而是帮助你判断“今晚是否值得准备/出发”。",
        ])
    return "\n".join([
        f"- Tilt: {tilt_level} (trend input)",
        f"- Seismic: {seismic_level} (USGS last 6h vs 7d baseline)",
        "- Rule: prioritise nights when **Tilt + Seismic** agree; then confirm with official updates/webcams/access.",
        "- This is not a long‑range eruption forecast—it's a decision aid for tonight.",
    ])
