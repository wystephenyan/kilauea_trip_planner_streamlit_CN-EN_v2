import os, traceback, importlib.util
import streamlit as st

APP_DIR = os.path.dirname(os.path.abspath(__file__))

def load_local_module(module_name: str, filename: str):
    path = os.path.join(APP_DIR, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing required file: {filename} (expected at {path})")
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not create import spec for {module_name} from {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

st.set_page_config(page_title="Kīlauea Trip Planner", page_icon="🌋", layout="wide")

# ---- Robust imports ----
try:
    live_data = load_local_module("live_data", "live_data.py")
    planner = load_local_module("planner", "planner.py")
    config = load_local_module("config", "config.py")
except Exception:
    st.error("Import failed. This usually means a missing file in the GitHub repo, or a dependency import error inside one of the modules.")
    st.code(traceback.format_exc())
    st.stop()

I18N = {
    "en": {
        "app_name": "Kīlauea Trip Planner",
        "app_tagline": "Pick a strong 5‑day window in 2026, then decide the best go‑night with real signals.",
        "language": "Language",
        "nav_go_to": "Go to",
        "home": "🏁 Home",
        "planner": "📅 Choose dates (2026)",
        "pulse": "📡 Live Pulse (Go / No‑Go)",
        "about": "ℹ️ About & Safety",
        "quick_tips": "Quick tips",
        "tip_1": "Night usually looks best (glow/fountains).",
        "tip_2": "Weather can block views even if lava is active.",
        "tip_3": "Always follow park closures and safety rules.",
        "start_here": "Start here in 30 seconds",
        "home_steps": "1) Choose a **5‑day window** (dark sky + drier‑season prior)\n\n2) During your trip, open **Live Pulse** daily\n\n3) Only go when **Seismic + Tilt** agree, then confirm with **official updates + webcams + access**",
        "what_is": "What this app is / isn't",
        "is_1": "✅ Plans windows using predictable viewing priors (moon darkness + seasonal visibility).",
        "is_2": "✅ Helps you decide **Go / No‑Go** using a simple Tilt + Seismic + Confirm rule.",
        "is_3": "❌ It does not predict eruptions months ahead.",
        "top_picks": "Top picks (2026)",
        "score": "Score",
        "new_moon_near": "New moon near",
        "view_priors_note": "These are viewing priors, not eruption predictions.",
        "two_numbers": "At a glance",
        "view_quality": "View Quality (0–100)",
        "go_reco": "Tonight recommendation",
        "next_step": "Next step",
        "next_step_sub": "Pick your travel window first, then use Live Pulse while you're there.",
        "open_planner": "Open **Choose dates (2026)** in the sidebar.",
        "choose_window_title": "Choose your 5‑day window (2026)",
        "choose_window_caption": "Ranks 5‑day windows by **new‑moon darkness** and a simple **drier‑season prior** (not an eruption forecast).",
        "controls": "Controls",
        "start_month": "Start month",
        "end_month": "End month",
        "show_top_n": "Show top N",
        "weight_dark": "Moon-darkness weight",
        "weight_dry": "Dry-season weight",
        "how_to_pick": "How to pick",
        "pick_1": "Want better lava glow at night? Keep darkness weight high.",
        "pick_2": "Want clearer‑sky odds? Increase dry‑season weight.",
        "pick_3": "Defaults are fine for most people.",
        "best_window": "Best window",
        "nearest_new_moon": "Nearest New Moon",
        "top_results": "Top results",
        "timeline": "Score timeline (quick glance)",
        "planner_footer": "After you choose dates, use Live Pulse to decide the best viewing night.",
        "pulse_title": "Live Pulse (Go / No‑Go)",
        "pulse_caption": "Uses public USGS earthquake data + your tilt trend input to recommend GO / READY / WATCH / LOW.",
        "loc_lookback": "Location & seismic lookback",
        "latitude": "Latitude",
        "longitude": "Longitude",
        "radius": "Radius (km)",
        "lookback": "Lookback window (for display)",
        "refresh": "🔄 Refresh seismic data",
        "fetch_fail": "Failed to fetch earthquake data.",
        "seismic": "Seismic",
        "tilt": "Tilt",
        "confirm": "Confirm",
        "seismic_status": "Seismic status",
        "tilt_status": "Tilt status",
        "recommendation": "Recommendation",
        "why": "Why",
        "eq_lookback": "EQ count (lookback)",
        "eq_mmax": "Max magnitude",
        "eq_rate_6h": "EQ rate (last 6h)",
        "eq_rate_7d": "Baseline rate (7d avg)",
        "ratio": "Rate ratio (6h / 7d)",
        "tilt_24h": "Tilt trend (24h)",
        "tilt_6h": "Tilt trend (6h)",
        "tilt_help": "Tip: focus on trend (↑/→/↓), not a magic number. Multi-station agreement is best.",
        "confirm_check": "Before you go, check these",
        "link_updates": "USGS Kīlauea updates",
        "link_vns": "USGS Volcano Notification Service (email alerts)",
        "link_webcams": "Webcams (NPS / USGS)",
        "link_park": "Hawaiʻi Volcanoes NP alerts / closures",
        "link_weather": "Weather forecast (Hilo area)",
        "confirm_done": "I checked (toggle)",
        "about_title": "About & Safety",
        "about_what": "What this app does",
        "about_a": "• **Planner:** chooses 2026 windows using viewing priors (moon + seasonal visibility).\n• **Live Pulse:** applies a conservative rule: Tilt + Seismic must agree, then you confirm with official sources.",
        "about_do": "What you should always do",
        "about_b": "• Follow official USGS + NPS guidance.\n• Stay in open, legal areas.\n• Be ready for weather/closures/vog/traffic changes.",
        "about_simple": "If you want it even simpler",
        "about_c": "Tell me your travel months and preference (dark sky vs clear weather) and I can set better defaults.",
        "low": "LOW",
        "watch": "WATCH",
        "ready": "READY",
        "go": "GO",
        "low_msg": "Low priority tonight. Still check official sources in case activity is visible.",
        "watch_msg": "Watch mode. Signals are mixed or moderate—monitor and be ready.",
        "ready_msg": "Ready mode. One signal is strong—check official updates + webcams often.",
        "go_msg": "Go mode. Signals align—if official updates/webcams/access look good, consider going tonight.",
    },
    "zh": {
        "app_name": "基拉韦厄火山行程规划器",
        "app_tagline": "先选 2026 年优质 5 天游玩窗口，再用真实信号决定今晚去不去。",
        "language": "语言",
        "nav_go_to": "导航",
        "home": "🏁 首页",
        "planner": "📅 选日期（2026）",
        "pulse": "📡 实时脉冲（去 / 不去）",
        "about": "ℹ️ 说明与安全",
        "quick_tips": "小贴士",
        "tip_1": "一般夜间观感最好（火光/喷发更明显）。",
        "tip_2": "即使有熔岩，天气也可能导致看不到（云/雾/雨）。",
        "tip_3": "务必遵守公园封闭区域与安全规则。",
        "start_here": "30 秒上手",
        "home_steps": "1）先选一个 **5 天游玩窗口**（暗夜 + 相对干季先验）\n\n2）到夏威夷后每天打开 **实时脉冲**\n\n3）只有当 **地震 + 倾斜趋势**一致，再去做 **官方更新 + 摄像头 + 开放情况**确认",
        "what_is": "这个工具能做什么 / 不能做什么",
        "is_1": "✅ 用可预测因素（新月暗夜 + 季节可见性先验）来规划日期窗口。",
        "is_2": "✅ 用保守规则给出“今晚去不去”：倾斜 + 地震一致，再做确认。",
        "is_3": "❌ 不能提前几个月预测喷发。",
        "top_picks": "2026 推荐窗口（示例）",
        "score": "分数",
        "new_moon_near": "新月接近",
        "view_priors_note": "这只是观感先验，不是喷发预测。",
        "two_numbers": "一眼看懂",
        "view_quality": "观感指数 (0–100)",
        "go_reco": "今晚建议",
        "next_step": "下一步",
        "next_step_sub": "先选日期窗口；到了当地再用实时脉冲决定哪晚出发。",
        "open_planner": "从左侧栏打开 **选日期（2026）**。",
        "choose_window_title": "选择你的 5 天游玩窗口（2026）",
        "choose_window_caption": "按 **新月暗夜** 与 **相对干季**排序（不是喷发预报）。",
        "controls": "设置",
        "start_month": "起始月份",
        "end_month": "结束月份",
        "show_top_n": "显示前 N 个",
        "weight_dark": "暗夜权重（新月）",
        "weight_dry": "干季权重",
        "how_to_pick": "怎么选更合适",
        "pick_1": "更想看夜间火光：把暗夜权重调高。",
        "pick_2": "更在意晴天概率：把干季权重调高。",
        "pick_3": "默认值一般就够用。",
        "best_window": "最佳窗口",
        "nearest_new_moon": "最近新月",
        "top_results": "排名结果",
        "timeline": "分数走势（快速预览）",
        "planner_footer": "选好日期后，用实时脉冲决定最佳观景夜。",
        "pulse_title": "实时脉冲（去 / 不去）",
        "pulse_caption": "用 USGS 公开地震数据 + 你输入的倾斜趋势，给出 GO / READY / WATCH / LOW 建议。",
        "loc_lookback": "位置与地震回看",
        "latitude": "纬度",
        "longitude": "经度",
        "radius": "半径（公里）",
        "lookback": "回看窗口（展示用）",
        "refresh": "🔄 刷新地震数据",
        "fetch_fail": "地震数据获取失败。",
        "seismic": "地震",
        "tilt": "倾斜",
        "confirm": "确认",
        "seismic_status": "地震状态",
        "tilt_status": "倾斜状态",
        "recommendation": "建议",
        "why": "原因",
        "eq_lookback": "地震数量（回看）",
        "eq_mmax": "最大震级",
        "eq_rate_6h": "地震率（近 6 小时）",
        "eq_rate_7d": "基线（7 天平均）",
        "ratio": "倍率（6h / 7d）",
        "tilt_24h": "倾斜趋势（24h）",
        "tilt_6h": "倾斜趋势（6h）",
        "tilt_help": "提示：看趋势（↑/→/↓），别迷信某个数值；多站点一致更可靠。",
        "confirm_check": "出发前请确认",
        "link_updates": "USGS 基拉韦厄官方更新",
        "link_vns": "USGS 火山通知订阅（邮件提醒）",
        "link_webcams": "摄像头（NPS / USGS）",
        "link_park": "火山国家公园警报/封闭信息",
        "link_weather": "天气预报（Hilo 周边）",
        "confirm_done": "我已检查（开关）",
        "about_title": "说明与安全",
        "about_what": "这个工具做什么",
        "about_a": "• **日期规划：** 用暗夜 + 季节可见性先验给 2026 年窗口排序。\n• **实时脉冲：** 使用保守规则：倾斜 + 地震一致，再做官方/摄像头/开放确认。",
        "about_do": "你必须一直做的事",
        "about_b": "• 以 USGS 与国家公园官方信息为准。\n• 只在开放且合法区域活动。\n• 注意天气、封路、vog、拥堵变化。",
        "about_simple": "如果你想再简单一点",
        "about_c": "告诉我你更偏好月份，以及更看重暗夜还是晴天，我可以改默认值。",
        "low": "LOW（低）",
        "watch": "WATCH（观察）",
        "ready": "READY（准备）",
        "go": "GO（出发）",
        "low_msg": "今晚优先级低。仍建议看官方信息，以防已出现可见活动。",
        "watch_msg": "观察模式：信号不一致或中等，继续监控。",
        "ready_msg": "准备模式：有一个信号较强，建议提高查看频率并关注官方/摄像头。",
        "go_msg": "出发模式：信号一致；如官方更新/摄像头/开放情况都OK，可考虑今晚出发。",
    },
}

if "lang" not in st.session_state:
    st.session_state["lang"] = "en"

def t(key: str) -> str:
    return I18N.get(st.session_state["lang"], I18N["en"]).get(key, key)

def pill(text: str):
    st.markdown(
        f"<span style='display:inline-block;padding:0.25rem 0.6rem;border-radius:999px;"
        f"border:1px solid rgba(120,120,120,0.35);font-size:0.9rem'>{text}</span>",
        unsafe_allow_html=True
    )

def status_badge(label: str, level: str):
    color = {"green":"rgba(0,140,0,0.15)","yellow":"rgba(200,140,0,0.18)","red":"rgba(180,0,0,0.18)"}.get(level,"rgba(120,120,120,0.12)")
    border = {"green":"rgba(0,140,0,0.35)","yellow":"rgba(200,140,0,0.35)","red":"rgba(180,0,0,0.35)"}.get(level,"rgba(120,120,120,0.25)")
    st.markdown(
        f"<span style='display:inline-block;padding:0.25rem 0.6rem;border-radius:10px;"
        f"background:{color};border:1px solid {border};font-weight:600'>{label}</span>",
        unsafe_allow_html=True
    )

def decide_go(tilt_level: str, seismic_level: str):
    if tilt_level == "red" and seismic_level == "red":
        return "go"
    if (tilt_level == "red" and seismic_level == "yellow") or (tilt_level == "yellow" and seismic_level == "red"):
        return "ready"
    if tilt_level == "green" and seismic_level == "green":
        return "low"
    return "watch"

with st.sidebar:
    st.markdown(f"# 🌋 {t('app_name')}")
    st.caption(t("app_tagline"))

    lang_choice = st.selectbox(t("language"), ["English", "中文"], index=0 if st.session_state["lang"]=="en" else 1)
    st.session_state["lang"] = "en" if lang_choice == "English" else "zh"

    page = st.radio(t("nav_go_to"), [t("home"), t("planner"), t("pulse"), t("about")], index=0)
    st.divider()
    st.markdown(f"### {t('quick_tips')}")
    st.write(f"• {t('tip_1')}")
    st.write(f"• {t('tip_2')}")
    st.write(f"• {t('tip_3')}")

if page == t("home"):
    st.markdown(f"# 🌋 {t('app_name')}")
    st.caption(t("app_tagline"))

    colA, colB, colC = st.columns([1.25,1,1])

    with colA:
        st.markdown(f"### {t('start_here')}")
        st.markdown(t("home_steps"))
        with st.expander(t("what_is")):
            st.write(t("is_1"))
            st.write(t("is_2"))
            st.write(t("is_3"))

    df = planner.rank_5day_windows_2026(month_range=(5,10), weights=planner.normalize_weights(0.35, 0.65))
    top3 = df.head(3)

    with colB:
        st.markdown(f"### {t('top_picks')}")
        for i, row in top3.iterrows():
            pill(f"#{i+1}  {row['start']} → {row['end']}")
            st.caption(f"{t('score')} {row['score']:.3f} • {t('new_moon_near')} {row['nearest_new_moon']}")
            st.write("")
        st.info(t("view_priors_note"))

    with colC:
        st.markdown(f"### {t('two_numbers')}")
        st.metric(t("view_quality"), int(round(top3.iloc[0]["score"]*100)))
        st.metric(t("go_reco"), "Use Live Pulse" if st.session_state["lang"]=="en" else "去“实时脉冲”")

    st.divider()
    st.markdown(f"## ➡️ {t('next_step')}")
    st.caption(t("next_step_sub"))
    st.write(t("open_planner"))

elif page == t("planner"):
    st.markdown(f"# 📅 {t('choose_window_title')}")
    st.caption(t("choose_window_caption"))

    with st.expander(t("controls"), expanded=True):
        col1, col2, col3 = st.columns([1,1,1.2])
        with col1:
            start_month = st.slider(t("start_month"), 1, 12, 5)
            end_month   = st.slider(t("end_month"), 1, 12, 10)
            top_n = st.slider(t("show_top_n"), 5, 50, 15)
        with col2:
            prefer_dark = st.slider(t("weight_dark"), 0.0, 1.0, 0.65, 0.05)
            prefer_dry = st.slider(t("weight_dry"), 0.0, 1.0, 0.35, 0.05)
        with col3:
            st.markdown(f"### {t('how_to_pick')}")
            st.write(f"• {t('pick_1')}")
            st.write(f"• {t('pick_2')}")
            st.write(f"• {t('pick_3')}")

    weights = planner.normalize_weights(prefer_dry, prefer_dark)
    df = planner.rank_5day_windows_2026(month_range=(start_month, end_month), weights=weights)

    best = df.iloc[0].to_dict()
    colA, colB, colC = st.columns([1,1,1.2])
    with colA:
        st.metric(t("best_window"), f"{best['start']} → {best['end']}")
    with colB:
        st.metric(t("view_quality"), f"{best['score']*100:.0f} / 100")
    with colC:
        st.metric(t("nearest_new_moon"), best["nearest_new_moon"])

    st.progress(min(1.0, max(0.0, float(best["score"]))))

    st.markdown(f"### {t('top_results')}")
    st.dataframe(df.head(top_n), use_container_width=True)

    st.markdown(f"### {t('timeline')}")
    chart_df = df.copy()
    chart_df["start"] = chart_df["start"].astype(str)
    st.line_chart(chart_df.set_index("start")[["score"]].head(60))

    st.info(t("planner_footer"))

elif page == t("pulse"):
    st.markdown(f"# 📡 {t('pulse_title')}")
    st.caption(t("pulse_caption"))

    with st.expander(t("loc_lookback"), expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            lat = st.number_input(t("latitude"), value=float(config.KILAUEA_LAT), format="%.6f")
            lon = st.number_input(t("longitude"), value=float(config.KILAUEA_LON), format="%.6f")
        with col2:
            radius_km = st.slider(t("radius"), 5, 50, int(config.DEFAULT_RADIUS_KM))
            display_hours = st.selectbox(t("lookback"), [1, 6, 24, 72, 168], index=2)

    if st.button(t("refresh")):
        st.session_state["refresh"] = st.session_state.get("refresh", 0) + 1

    try:
        seismic = live_data.get_seismic_summary(lat, lon, radius_km=radius_km, display_hours=display_hours)
    except Exception:
        st.error(t("fetch_fail"))
        st.code(traceback.format_exc())
        st.stop()

    st.divider()
    st.markdown(f"## {t('recommendation')}")
    cols = st.columns([1,1,1])

    with cols[0]:
        st.markdown(f"### {t('seismic')}")
        status_badge(t("seismic_status"), seismic["level"])
        st.metric(t("eq_lookback"), int(seismic["eq_count_display"]))
        st.metric(t("eq_mmax"), "—" if seismic["mmax_display"] is None else f"{seismic['mmax_display']:.1f}")
        st.metric(t("eq_rate_6h"), f"{seismic['rate_6h']:.2f} /h")
        st.metric(t("eq_rate_7d"), f"{seismic['rate_7d']:.2f} /h")
        st.metric(t("ratio"), f"{seismic['ratio_6h_7d']:.2f}x")
        st.caption(seismic["explain"])

    with cols[1]:
        st.markdown(f"### {t('tilt')}")
        opt = ["↑", "→", "↓"]
        tilt24 = st.radio(t("tilt_24h"), opt, horizontal=True, index=1, key="tilt24")
        tilt6 = st.radio(t("tilt_6h"), opt, horizontal=True, index=1, key="tilt6")
        st.caption(t("tilt_help"))

        tilt_level, tilt_explain = live_data.classify_tilt(tilt24, tilt6, lang=st.session_state["lang"])
        status_badge(t("tilt_status"), tilt_level)
        st.caption(tilt_explain)

    with cols[2]:
        st.markdown(f"### {t('confirm')}")
        st.markdown(t("confirm_check"))

        st.link_button(t("link_updates"), live_data.USGS_KILAUEA_UPDATES)
        st.link_button(t("link_vns"), live_data.USGS_VNS)
        st.link_button(t("link_webcams"), live_data.WEBCAMS_LINK)
        st.link_button(t("link_park"), live_data.NPS_ALERTS_LINK)
        st.link_button(t("link_weather"), live_data.WEATHER_LINK)

        checked = st.toggle(t("confirm_done"), value=False)

    reco_key = decide_go(tilt_level, seismic["level"])
    reco_label = t(reco_key)
    msg_key = f"{reco_key}_msg"
    st.subheader(f"{t('recommendation')}: {reco_label}")
    st.write(t(msg_key))

    if reco_key == "go" and not checked:
        st.warning("Confirm step not completed yet." if st.session_state["lang"]=="en" else "你还没有完成确认步骤。")
    elif reco_key == "go" and checked:
        st.success("If webcams + official updates + access are OK, tonight is a strong candidate." if st.session_state["lang"]=="en"
                   else "如果摄像头/官方更新/开放情况都OK，今晚很值得考虑出发。")

    st.divider()
    st.markdown(f"### {t('why')}")
    st.markdown(live_data.explain_reco(tilt_level, seismic["level"], lang=st.session_state["lang"]))

else:
    st.markdown(f"# ℹ️ {t('about_title')}")
    st.markdown(f"### {t('about_what')}")
    st.markdown(t("about_a"))
    st.markdown(f"### {t('about_do')}")
    st.markdown(t("about_b"))
    st.markdown(f"### {t('about_simple')}")
    st.markdown(t("about_c"))
