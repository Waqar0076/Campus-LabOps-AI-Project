def get_css(dark: bool = False) -> str:
    if dark:
        bg           = "#0F172A"
        surface      = "#1E293B"
        surface2     = "#263548"
        text         = "#F1F5F9"
        text_muted   = "#94A3B8"
        border       = "#334155"
        accent       = "#818CF8"
        accent_soft  = "rgba(129,140,248,0.15)"
        btn_bg       = "#6366F1"
        btn_hover    = "#4F46E5"
        input_bg     = "#1E293B"
        input_border = "#475569"
        shadow       = "rgba(0,0,0,0.45)"
        shadow_sm    = "rgba(0,0,0,0.25)"
        card_top     = "#6366F1"
        tab_sel_bg   = "#263548"
        success_bg   = "rgba(16,185,129,0.15)"
        error_bg     = "rgba(239,68,68,0.15)"
    else:
        bg           = "#F1F5F9"
        surface      = "#FFFFFF"
        surface2     = "#F8FAFC"
        text         = "#0F172A"
        text_muted   = "#64748B"
        border       = "#E2E8F0"
        accent       = "#4F46E5"
        accent_soft  = "rgba(79,70,229,0.08)"
        btn_bg       = "#4F46E5"
        btn_hover    = "#4338CA"
        input_bg     = "#FFFFFF"
        input_border = "#CBD5E1"
        shadow       = "rgba(0,0,0,0.08)"
        shadow_sm    = "rgba(0,0,0,0.05)"
        card_top     = "#4F46E5"
        tab_sel_bg   = "#FFFFFF"
        success_bg   = "rgba(16,185,129,0.08)"
        error_bg     = "rgba(239,68,68,0.08)"

    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ── Reset & Base ── */
html, body, [data-testid="stAppViewContainer"],
[data-testid="stMain"], .main {{
    background-color: {bg} !important;
    font-family: 'Inter', sans-serif !important;
}}

[data-testid="stHeader"] {{
    background-color: {bg} !important;
    border-bottom: 1px solid {border};
}}

[data-testid="stToolbar"] {{
    display: none;
}}

.block-container {{
    padding: 2rem 2.5rem 4rem !important;
    max-width: 1400px !important;
}}

/* ── Typography ── */
h1 {{
    color: {text} !important;
    font-size: 1.75rem !important;
    font-weight: 700 !important;
    letter-spacing: -0.025em !important;
    line-height: 1.2 !important;
}}
h2, h3 {{
    color: {text} !important;
    font-weight: 600 !important;
    letter-spacing: -0.015em !important;
}}
p, span, label, div {{
    font-family: 'Inter', sans-serif !important;
}}
[data-testid="stCaptionContainer"] p,
.stCaption p {{
    color: {text_muted} !important;
    font-size: 0.875rem !important;
}}
[data-testid="stMarkdownContainer"] p {{
    color: {text} !important;
}}

/* ── Metric Cards ── */
.metric-card {{
    background: {surface};
    padding: 22px 20px 18px;
    border-radius: 14px;
    text-align: center;
    border: 1px solid {border};
    border-top: 3px solid {card_top};
    box-shadow: 0 2px 12px {shadow};
    transition: box-shadow 0.2s ease, transform 0.2s ease;
    cursor: default;
}}
.metric-card:hover {{
    box-shadow: 0 6px 20px {shadow};
    transform: translateY(-2px);
}}
.metric-title {{
    font-size: 11px;
    font-weight: 600;
    color: {text_muted};
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 8px;
}}
.metric-value {{
    font-size: 2rem;
    font-weight: 700;
    color: {text};
    letter-spacing: -0.03em;
    line-height: 1;
}}

/* ── Section Cards ── */
.section-card {{
    background: {surface};
    padding: 24px;
    border-radius: 14px;
    border: 1px solid {border};
    box-shadow: 0 2px 12px {shadow_sm};
    height: 100%;
}}
.section-card h2, .section-card h3 {{
    font-size: 1rem !important;
    font-weight: 600 !important;
    color: {text} !important;
    margin-bottom: 4px !important;
}}

/* ── Divider ── */
.section-divider {{
    height: 1px;
    background: {border};
    margin: 1.5rem 0;
    border: none;
}}

/* ── Primary Button (Run AI Agent) ── */
.stButton > button {{
    background: {btn_bg} !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    padding: 11px 22px !important;
    letter-spacing: 0.02em !important;
    transition: background 0.18s ease, box-shadow 0.18s ease, transform 0.1s ease !important;
    box-shadow: 0 2px 8px {accent_soft} !important;
}}
.stButton > button:hover {{
    background: {btn_hover} !important;
    box-shadow: 0 4px 14px {accent_soft} !important;
    transform: translateY(-1px) !important;
}}
.stButton > button:active {{
    transform: translateY(0) !important;
    box-shadow: none !important;
}}

/* ── Toggle (Dark/Light switch) ── */
[data-testid="stToggle"] > label {{
    color: {text} !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}}
[data-testid="stToggle"] span[data-checked="true"] {{
    background-color: {accent} !important;
}}

/* ── Text Area ── */
.stTextArea textarea {{
    background-color: {input_bg} !important;
    border: 1.5px solid {input_border} !important;
    border-radius: 10px !important;
    color: {text} !important;
    font-size: 14px !important;
    font-family: 'Inter', sans-serif !important;
    padding: 12px 14px !important;
    line-height: 1.6 !important;
    transition: border-color 0.18s ease, box-shadow 0.18s ease !important;
    resize: vertical;
}}
.stTextArea textarea:focus {{
    border-color: {accent} !important;
    box-shadow: 0 0 0 3px {accent_soft} !important;
    outline: none !important;
}}
.stTextArea textarea::placeholder {{
    color: {text_muted} !important;
    opacity: 0.75;
}}
.stTextArea label {{
    color: {text} !important;
    font-weight: 500 !important;
    font-size: 13px !important;
}}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {{
    background: {surface2};
    border-radius: 12px;
    padding: 4px 6px;
    border: 1px solid {border};
    gap: 2px;
}}
.stTabs [data-baseweb="tab"] {{
    border-radius: 8px !important;
    color: {text_muted} !important;
    font-weight: 500 !important;
    font-size: 13px !important;
    padding: 8px 18px !important;
    transition: background 0.15s ease !important;
}}
.stTabs [data-baseweb="tab"]:hover {{
    background: {accent_soft} !important;
    color: {accent} !important;
}}
.stTabs [aria-selected="true"] {{
    background: {tab_sel_bg} !important;
    color: {accent} !important;
    font-weight: 600 !important;
    box-shadow: 0 1px 6px {shadow_sm} !important;
}}
.stTabs [data-baseweb="tab-panel"] {{
    padding-top: 16px !important;
}}

/* ── Alerts ── */
[data-testid="stAlert"][data-type="success"] {{
    background: {success_bg} !important;
    border: 1px solid rgba(16,185,129,0.3) !important;
    border-radius: 10px !important;
    color: {text} !important;
}}
[data-testid="stAlert"][data-type="error"] {{
    background: {error_bg} !important;
    border: 1px solid rgba(239,68,68,0.3) !important;
    border-radius: 10px !important;
    color: {text} !important;
}}

/* ── DataFrame ── */
[data-testid="stDataFrame"] {{
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid {border} !important;
}}
[data-testid="stDataFrame"] th {{
    background: {surface2} !important;
    color: {text} !important;
    font-weight: 600 !important;
    font-size: 12px !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}}
[data-testid="stDataFrame"] td {{
    color: {text} !important;
    font-size: 13px !important;
    background: {surface} !important;
}}

/* ── JSON viewer ── */
.stJson {{
    background: {surface2} !important;
    border: 1px solid {border} !important;
    border-radius: 10px !important;
    padding: 12px !important;
}}

/* ── Spinner ── */
[data-testid="stSpinner"] > div {{
    border-top-color: {accent} !important;
}}
[data-testid="stSpinner"] p {{
    color: {text_muted} !important;
    font-size: 13px !important;
}}

/* ── Scrollbar ── */
::-webkit-scrollbar {{ width: 5px; height: 5px; }}
::-webkit-scrollbar-track {{ background: {surface2}; }}
::-webkit-scrollbar-thumb {{ background: {border}; border-radius: 4px; }}
::-webkit-scrollbar-thumb:hover {{ background: {text_muted}; }}
</style>
"""
