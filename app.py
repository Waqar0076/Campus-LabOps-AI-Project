import streamlit as st
import pandas as pd
from agent import parse_query
from scheduler import check_availability, suggest_alternatives, book_lab, load_data
from styles import get_css

st.set_page_config(
    page_title="Campus LabOps AI Command Center",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Theme state (default: light) ──
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

st.markdown(get_css(st.session_state.dark_mode), unsafe_allow_html=True)

# ── Header ──
hdr_left, hdr_right = st.columns([7, 1])

with hdr_left:
    st.title("Campus LabOps AI Command Center")
    st.caption("Grok-powered institutional lab scheduling, semester allocation & smart booking")

with hdr_right:
    st.markdown("<div style='height: 14px'></div>", unsafe_allow_html=True)
    dark = st.toggle(
        "Dark Mode",
        value=st.session_state.dark_mode,
        key="dark_mode_toggle",
        help="Switch between light and dark theme",
    )
    if dark != st.session_state.dark_mode:
        st.session_state.dark_mode = dark
        st.rerun()

st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

# ── Metrics ──
df = load_data()
total_labs = df["lab"].nunique()
booked     = (df["status"] == "Booked").sum()
free       = (df["status"] == "Free").sum()
util       = round((booked / len(df)) * 100, 1)

c1, c2, c3, c4 = st.columns(4)
metrics = [
    ("Total Labs",      total_labs),
    ("Active Bookings", booked),
    ("Available Slots", free),
    ("Utilization",     f"{util}%"),
]

for col, (title, val) in zip([c1, c2, c3, c4], metrics):
    with col:
        st.markdown(
            f'<div class="metric-card">'
            f'<div class="metric-title">{title}</div>'
            f'<div class="metric-value">{val}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Query + Response columns ──
left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Ask Campus LabOps AI")
    st.caption("Powered by Grok — query availability, detect conflicts, or book labs in plain English.")
    query = st.text_area(
        "Your query",
        placeholder=(
            "Is F1-Lab 3 free at 2pm Thursday?\n"
            "Book F2-Lab 5 on Friday at 3pm for ADSE AI Workshop\n"
            "Find any free lab on Thursday at 2pm\n"
            "Is F2-Lab 2 available Friday 3pm?"
        ),
        height=200,
        label_visibility="collapsed",
    )
    run = st.button("Run AI Agent", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("AI Response")
    st.caption("Results and alternatives will appear here after you run a query.")
    response_box    = st.empty()
    alts_container  = st.empty()
    st.markdown("</div>", unsafe_allow_html=True)

# ── Handle query ──
if run and query.strip():
    with st.spinner("Grok AI is analysing your query..."):
        try:
            parsed = parse_query(query)
        except Exception as e:
            st.error("Grok API request failed. Please check your API key, free-tier quota, or model access.")
            st.caption(f"Technical details: {e}")
            st.stop()

    lab      = parsed.get("lab", "")
    day      = parsed.get("day", "")
    time     = parsed.get("time", "")
    intent   = parsed.get("intent", "check")
    purpose  = parsed.get("purpose", "Availability Check")
    semester = parsed.get("semester", "N/A")

    if intent == "check":
        result = check_availability(lab, day, time)
        if result["available"]:
            response_box.success(result["message"])
        else:
            response_box.error(result["message"])
            alts = suggest_alternatives(day, time)
            if alts:
                with alts_container.container():
                    st.markdown("**Suggested Alternatives**")
                    st.dataframe(pd.DataFrame(alts), use_container_width=True, hide_index=True)

    elif intent == "book":
        result = check_availability(lab, day, time)
        if result["available"]:
            success = book_lab(lab, day, time, purpose, semester)
            if success:
                response_box.success(
                    f"Booking confirmed — **{lab}** reserved on **{day}** at **{time}** "
                    f"for **{semester}** ({purpose})."
                )
                st.rerun()
            else:
                response_box.error("Booking failed. The slot may already be taken.")
        else:
            response_box.error(result["message"])
            alts = suggest_alternatives(day, time)
            if alts:
                with alts_container.container():
                    st.markdown("**Suggested Alternatives**")
                    st.dataframe(pd.DataFrame(alts), use_container_width=True, hide_index=True)

    # ── Output tabs ──
    st.markdown("<br>", unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["Agent Reasoning", "Live Schedule"])

    with tab1:
        st.json(parsed)

    with tab2:
        st.dataframe(load_data(), use_container_width=True, hide_index=True)
