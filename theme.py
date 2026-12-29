"""Design system for Smart Kitchen AI: tokens, fonts, and responsive CSS."""

LOGO_SVG = """
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"
     stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
  <path d="M4 12h16a8 8 0 0 1-16 0Z"/>
  <path d="M8.5 20h7"/>
  <path d="M9.6 8.3c0-1.3.9-1.8.9-3.2"/>
  <path d="M14 8.3c0-1.3.9-1.8.9-3.2"/>
</svg>
""".strip()

# Reusable inline icons (24x24 stroke icons).
ICON_LEAF = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg>'
ICON_CAMERA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3Z"/><circle cx="12" cy="13" r="3.2"/></svg>'
ICON_PAN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 21a2 2 0 0 1-2-2v-6a5 5 0 0 1 10 0v6a2 2 0 0 1-2 2H7Z"/><path d="M15 10h3.5a2.5 2.5 0 0 0 2.5-2.5V6"/><path d="M9.5 4.5c0-1 .8-1.4.8-2.5"/><path d="M12.5 4.5c0-1 .8-1.4.8-2.5"/></svg>'
ICON_CART = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/></svg>'
ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/></svg>'
ICON_MONITOR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/></svg>'
ICON_SPARK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3Z"/><path d="m19 17 .7 1.8L21.5 20l-1.8.7L19 22.5l-.7-1.8L16.5 20l1.8-1.2L19 17Z"/></svg>'
ICON_CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
ICON_ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
ICON_CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
ICON_SHIELD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><path d="m9 12 2 2 4-4"/></svg>'

BASE_CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700;9..40,800&family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,600&family=Noto+Sans+Myanmar:wght@400;500;600;700&display=swap');

:root {
    --forest: #143F33;
    --forest-deep: #0B2B23;
    --forest-soft: #1F5B49;
    --sage: #E6EFE8;
    --sage-2: #D3E5D9;
    --cream: #FAF6EE;
    --cream-2: #F4EFE4;
    --paper: #FFFFFF;
    --ink: #17332B;
    --muted: #5E7168;
    --line: #E4E8DF;
    --line-strong: #D3DBD1;
    --accent: #E26845;
    --accent-deep: #C24E2E;
    --accent-soft: #FBE7DE;
    --gold: #F1B84B;
    --gold-soft: #FDF3DE;
    --font-body: 'DM Sans', 'Noto Sans Myanmar', 'Myanmar Text', 'Myanmar Sangam MN', 'Padauk', 'Segoe UI', system-ui, -apple-system, sans-serif;
    --font-display: 'Fraunces', 'Noto Sans Myanmar', 'Myanmar Text', 'Myanmar Sangam MN', 'Padauk', Georgia, 'Times New Roman', serif;
    --shadow-soft: 0 14px 36px rgba(18, 61, 50, 0.07);
    --shadow-hover: 0 22px 50px rgba(18, 61, 50, 0.12);
    --radius-xl: 28px;
    --radius-lg: 22px;
    --radius-md: 16px;
}

html { scroll-behavior: smooth; }
.lang-marker-my { display: none !important; }

.stApp {
    background:
        radial-gradient(1100px 520px at 90% -8%, rgba(241, 184, 75, 0.12), transparent 62%),
        radial-gradient(900px 520px at -8% 8%, rgba(20, 63, 51, 0.07), transparent 62%),
        var(--cream);
    color: var(--ink);
    font-family: var(--font-body);
    -webkit-font-smoothing: antialiased;
}

.stApp, .stApp button, .stApp input, .stApp textarea, .stApp select {
    font-family: var(--font-body);
}

[data-testid="stIconMaterial"] {
    font-family: 'Material Symbols Rounded' !important;
}

[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stStatusWidget"], .stAppDeployButton, #MainMenu, footer:not(.lp-footer) {
    display: none !important;
}

.stApp [data-testid="stMainBlockContainer"] {
    max-width: 1220px !important;
    padding: 0 2rem 4.5rem !important;
}

.stApp [data-testid="stMarkdownContainer"] {
    font-family: var(--font-body);
    /* Streamlit offsets this by -1rem for paragraph margins; our rich HTML blocks
       have no trailing margin, which was clipping/overlapping wrapped content. */
    margin-bottom: 0 !important;
}

/* Streamlit injects anchor-link affordances into raw HTML headings. */
.stApp [data-testid="stHeaderActionElements"] { display: none !important; }

.stApp button [data-testid="stMarkdownContainer"],
.stApp button [data-testid="stMarkdownContainer"] p {
    color: inherit !important;
}

/* Streamlit adds tall vertical padding to headings inside HTML blocks. */
.card-head h3, .feature-card h3, .how-step h4, .screens-copy h2,
.promise-panel h3, .section-mini h3, .rc-title, .scan-title,
.cta-title, .lp-section-title, .ws-title, .results-title, .menu-title,
.lp-hero-title, .screens-copy h2 {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
}

.stApp [data-testid="stMarkdownContainer"] > :last-child { margin-bottom: 0; }

.stApp [data-testid="stAppViewContainer"] { overflow-x: hidden; }

/* Keep Streamlit element wrappers from squashing rich HTML blocks. */
.stApp [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"] {
    flex-shrink: 0 !important;
}

::selection { background: rgba(226, 104, 69, 0.22); }

/* ---------- Shared brand ---------- */
.brand {
    display: inline-flex;
    align-items: center;
    gap: 0.65rem;
    text-decoration: none !important;
    color: var(--ink) !important;
    font-weight: 800;
    font-size: 1.08rem;
    letter-spacing: -0.03em;
    white-space: nowrap;
}
.brand:hover { color: var(--ink) !important; }
.brand-mark {
    width: 36px;
    height: 36px;
    border-radius: 12px;
    display: grid;
    place-items: center;
    background: linear-gradient(145deg, var(--forest-soft), var(--forest-deep));
    color: #F9F4E8;
    box-shadow: 0 8px 18px rgba(20, 63, 51, 0.24);
    flex: 0 0 auto;
}
.brand-mark svg { width: 20px; height: 20px; }
.brand-ai {
    color: var(--accent);
    font-family: var(--font-display);
    font-style: italic;
    font-weight: 600;
    margin-left: 0.08rem;
}

.eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--accent-deep);
}
.eyebrow::before {
    content: "";
    width: 22px;
    height: 2px;
    border-radius: 99px;
    background: var(--accent);
    display: inline-block;
}

/* ---------- Streamlit button system ---------- */
.stApp button[kind="primary"],
.stApp button[kind="secondary"],
.stApp button[kind="tertiary"] {
    min-height: 2.85rem;
    padding: 0.68rem 1.35rem;
    border-radius: 999px !important;
    font-weight: 700;
    font-size: 0.95rem;
    letter-spacing: -0.01em;
    transition: transform 0.16s ease, box-shadow 0.16s ease, background 0.16s ease, border-color 0.16s ease;
    box-shadow: none;
}
.stApp button[kind="primary"] {
    background: var(--accent) !important;
    border: 1px solid var(--accent) !important;
    color: #FFFFFF !important;
    box-shadow: 0 10px 22px rgba(226, 104, 69, 0.24) !important;
}
.stApp button[kind="primary"]:hover {
    background: var(--accent-deep) !important;
    border-color: var(--accent-deep) !important;
    color: #FFFFFF !important;
    transform: translateY(-1px);
    box-shadow: 0 14px 28px rgba(194, 78, 46, 0.28) !important;
}
.stApp button[kind="primary"]:active { transform: translateY(0); }
.stApp button[kind="secondary"] {
    background: var(--paper) !important;
    border: 1px solid var(--line-strong) !important;
    color: var(--ink) !important;
}
.stApp button[kind="secondary"]:hover {
    background: #F3F8F3 !important;
    border-color: #B9CEC0 !important;
    color: var(--forest) !important;
    transform: translateY(-1px);
}
.stApp button[kind="tertiary"] {
    background: transparent !important;
    border: 1px solid transparent !important;
    color: var(--forest) !important;
}
.stApp button[kind="tertiary"]:hover { background: var(--sage) !important; }
.stApp button:focus-visible {
    outline: 3px solid rgba(226, 104, 69, 0.35) !important;
    outline-offset: 2px;
}
.stApp [data-testid="stDownloadButton"] button { width: 100%; }

/* ---------- Inputs ---------- */
.stApp [data-testid="stTextInput"] [data-baseweb="base-input"],
.stApp [data-testid="stTextInput"] [data-baseweb="input"],
.stApp [data-testid="stTextArea"] [data-baseweb="textarea"],
.stApp [data-testid="stTextInput"] > div > div,
.stApp [data-testid="stTextArea"] > div > div {
    background: #FCFDFB !important;
    border: 1.5px solid var(--line-strong) !important;
    border-radius: 14px !important;
    box-shadow: inset 0 1px 2px rgba(20, 63, 51, 0.03) !important;
    transition: border-color 0.16s ease, box-shadow 0.16s ease;
}
.stApp [data-testid="stTextInput"] input,
.stApp [data-testid="stTextArea"] textarea {
    background: transparent !important;
    color: var(--ink) !important;
    font-size: 0.98rem !important;
    line-height: 1.55 !important;
    padding: 0.1rem 0.15rem !important;
}
.stApp [data-testid="stTextArea"] textarea { padding: 0.55rem 0.3rem !important; }
.stApp [data-testid="stTextInput"] [data-baseweb="base-input"]:focus-within,
.stApp [data-testid="stTextInput"] [data-baseweb="input"]:focus-within,
.stApp [data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within,
.stApp [data-testid="stTextInput"] > div:focus-within > div,
.stApp [data-testid="stTextArea"] > div:focus-within > div {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 4px rgba(226, 104, 69, 0.13) !important;
}
.stApp [data-testid="stTextInput"] input::placeholder,
.stApp [data-testid="stTextArea"] textarea::placeholder { color: #8FA097 !important; }
.stApp [data-testid="stWidgetLabel"] label p { font-weight: 600; color: var(--ink); }

/* ---------- File uploader ---------- */
.stApp [data-testid="stFileUploader"] > label { display: none; }
.stApp [data-testid="stFileUploaderDropzone"] {
    background: #FBFCF8 !important;
    border: 1.6px dashed #B9CFC0 !important;
    border-radius: 20px !important;
    padding: 1.7rem 1.1rem !important;
    transition: border-color 0.16s ease, background 0.16s ease;
}
.stApp [data-testid="stFileUploaderDropzone"]:hover {
    border-color: var(--accent) !important;
    background: #FFFBF6 !important;
}
.stApp [data-testid="stFileUploaderDropzone"] button {
    border-radius: 999px !important;
    min-height: 2.5rem;
    padding: 0.5rem 1.15rem;
    font-weight: 700;
    background: var(--paper) !important;
    border: 1px solid var(--line-strong) !important;
    color: var(--forest) !important;
}
.stApp [data-testid="stFileUploaderDropzone"] button:hover {
    border-color: var(--accent) !important;
    color: var(--accent-deep) !important;
}
.stApp [data-testid="stFileUploaderDropzone"] small,
.stApp [data-testid="stFileUploaderDropzone"] span {
    color: var(--muted) !important;
    font-size: 0.82rem !important;
}
.stApp [data-testid="stFileUploaderFile"] {
    background: var(--paper) !important;
    border: 1px solid var(--line) !important;
    border-radius: 14px !important;
    padding: 0.65rem 0.85rem !important;
}

/* ---------- Checkbox ---------- */
.stApp [data-testid="stCheckbox"] label {
    font-size: 0.95rem;
    color: var(--ink);
    font-weight: 500;
}
.stApp [data-testid="stCheckbox"] { min-height: 2rem; }

/* ---------- Alert ---------- */
.stApp [data-testid="stAlert"] {
    border-radius: 16px !important;
    padding: 0.85rem 1rem !important;
    font-size: 0.93rem !important;
}

/* ---------- Expander / code ---------- */
.stApp [data-testid="stExpander"] {
    border: 1px solid var(--line) !important;
    border-radius: 16px !important;
    background: #FBFCF9 !important;
    overflow: hidden;
    box-shadow: none !important;
}
.stApp [data-testid="stExpander"] summary {
    padding: 0.85rem 1rem !important;
    font-weight: 600 !important;
    font-size: 0.93rem !important;
    color: var(--ink) !important;
}
.stApp [data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    padding: 0.25rem 1rem 1rem !important;
}
.stApp [data-testid="stExpander"] pre {
    background: var(--paper) !important;
    border: 1px solid var(--line) !important;
    border-radius: 12px !important;
    font-size: 0.85rem !important;
    white-space: pre-wrap !important;
    word-break: break-word;
}
.stApp pre {
    font-family: ui-monospace, 'Cascadia Code', 'SFMono-Regular', Menlo, monospace !important;
}

/* ---------- Popover ---------- */
.stApp [data-testid="stPopoverBody"] {
    background: var(--paper) !important;
    border: 1px solid var(--line) !important;
    border-radius: 20px !important;
    box-shadow: 0 24px 60px rgba(15, 45, 36, 0.2) !important;
    padding: 1rem 1.05rem !important;
    max-width: min(340px, 92vw) !important;
}
.stApp [data-testid="stPopoverBody"] [data-testid="stMarkdownContainer"] p {
    font-size: 0.9rem;
    line-height: 1.5;
}

/* ---------- Slider ---------- */
.stApp [data-testid="stSlider"] [role="slider"] { box-shadow: 0 2px 8px rgba(20, 63, 51, 0.25); }

/* ---------- Toast / spinner ---------- */
.stApp [data-testid="stSpinner"] i { border-top-color: var(--accent) !important; }

/* =========================================================
   LANDING PAGE
   ========================================================= */
.lp-nav-wrap { }

.st-key-lp_nav {
    position: sticky;
    top: 0;
    z-index: 500;
    margin: 0 -2rem;
    padding: 0.7rem 2rem;
    background: rgba(250, 246, 238, 0.86);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-bottom: 1px solid rgba(222, 229, 220, 0.75);
}
.st-key-lp_nav [data-testid="stHorizontalBlock"] { align-items: center; gap: 0.75rem; }
.st-key-lp_nav [data-testid="stColumn"]:not(:first-child) { display: flex; justify-content: flex-end; align-items: center; }
.st-key-lp_nav .stButton { display: flex; justify-content: flex-end; }
.st-key-lp_nav .stButton button {
    min-height: 2.6rem;
    padding: 0.5rem 1.25rem;
    font-size: 0.9rem;
    white-space: nowrap;
    background: var(--forest) !important;
    border: 1px solid var(--forest) !important;
    color: #FBF7EE !important;
    box-shadow: 0 8px 18px rgba(20, 63, 51, 0.18) !important;
}
.st-key-lp_nav .stButton button,
.st-key-lp_nav .stButton button p,
.st-key-lp_nav .stButton button span { color: #FBF7EE !important; }
.st-key-lp_nav .stButton button:hover {
    background: var(--forest-deep) !important;
    border-color: var(--forest-deep) !important;
    color: #fff !important;
}
.st-key-lp_nav .st-key-landing_lang_toggle button {
    background: rgba(255, 255, 255, 0.82) !important;
    border: 1px solid var(--line-strong) !important;
    color: var(--forest) !important;
    box-shadow: none !important;
    padding: 0.5rem 0.85rem;
    gap: 0.25rem;
}
.st-key-lp_nav .st-key-landing_lang_toggle button p,
.st-key-lp_nav .st-key-landing_lang_toggle button span { color: var(--forest) !important; }
.st-key-lp_nav .st-key-landing_lang_toggle button:hover {
    background: var(--sage) !important;
    border-color: #B9CEC0 !important;
    color: var(--forest-deep) !important;
}

.lp-nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
}
.lp-links {
    display: flex;
    align-items: center;
    gap: 1.65rem;
    margin-left: auto;
    margin-right: 1.2rem;
}
.lp-links a {
    color: var(--muted) !important;
    text-decoration: none !important;
    font-size: 0.92rem;
    font-weight: 600;
    transition: color 0.15s ease;
    white-space: nowrap;
}
.lp-links a:hover { color: var(--forest) !important; }

.st-key-hero_cols { margin-top: 2.4rem; }
.st-key-hero_cols [data-testid="stHorizontalBlock"] {
    align-items: flex-start;
    gap: 2.5rem;
}
.st-key-hero_cols .stMarkdown { height: auto !important; }
.st-key-hero_cols [data-testid="stVerticalBlock"] { overflow: visible; }

.lp-hero-copy { padding: 0.5rem 0; }
.lp-hero-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.42rem 0.9rem 0.42rem 0.55rem;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.75);
    border: 1px solid rgba(20, 63, 51, 0.12);
    color: var(--forest);
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    box-shadow: 0 6px 16px rgba(20, 63, 51, 0.05);
}
.lp-hero-pill .spark {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: var(--accent-soft);
    color: var(--accent-deep);
    display: grid;
    place-items: center;
}
.lp-hero-pill .spark svg { width: 13px; height: 13px; }

.lp-hero-title {
    font-family: var(--font-display) !important;
    font-weight: 600 !important;
    font-size: clamp(2.55rem, 5vw, 4.05rem) !important;
    line-height: 1.03 !important;
    letter-spacing: -0.035em !important;
    color: var(--forest-deep) !important;
    margin: 1.25rem 0 1.1rem !important;
    padding: 0 !important;
}
.lp-hero-title em {
    font-style: italic;
    color: var(--accent);
    position: relative;
    white-space: nowrap;
}
.lp-hero-title .underline {
    background-image: linear-gradient(transparent 62%, rgba(241, 184, 75, 0.55) 62%);
    background-repeat: no-repeat;
    background-size: 100% 100%;
    padding: 0 0.05em;
}
.lp-hero-sub {
    color: var(--muted);
    font-size: 1.06rem;
    line-height: 1.65;
    max-width: 34rem;
    margin: 0 0 1.5rem;
}

.st-key-hero_cta { max-width: 310px; }
.st-key-hero_cta .stButton button {
    min-height: 3.35rem;
    font-size: 1.02rem;
    width: 100%;
    box-shadow: 0 16px 34px rgba(226, 104, 69, 0.3) !important;
}
.lp-hero-meta {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.45rem 1.05rem;
    margin-top: 1.15rem;
    color: var(--muted);
    font-size: 0.83rem;
    font-weight: 600;
}
.lp-hero-meta span { display: inline-flex; align-items: center; gap: 0.35rem; }
.lp-hero-meta .tick {
    width: 17px;
    height: 17px;
    border-radius: 50%;
    background: var(--sage-2);
    color: var(--forest);
    display: inline-grid;
    place-items: center;
}
.lp-hero-meta .tick svg { width: 10px; height: 10px; }
.lp-hero-meta a {
    color: var(--forest) !important;
    font-weight: 700;
    text-decoration: none !important;
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    border-bottom: 1.5px solid rgba(20, 63, 51, 0.25);
    padding-bottom: 1px;
}
.lp-hero-meta a svg { width: 13px; height: 13px; }

/* Hero stage */
.hero-stage {
    position: relative;
    min-height: 490px;
    isolation: isolate;
}
.stage-blob {
    position: absolute;
    border-radius: 50%;
    z-index: -1;
    filter: blur(2px);
}
.blob-a {
    width: 330px;
    height: 330px;
    right: 4%;
    top: 8%;
    background: radial-gradient(circle at 35% 30%, #E3F0E5, #CFE3D5 70%);
}
.blob-b {
    width: 190px;
    height: 190px;
    left: 8%;
    bottom: 6%;
    background: radial-gradient(circle at 40% 35%, #FCE4D8, #F7CDB9 75%);
    opacity: 0.85;
}
.stage-dots {
    position: absolute;
    inset: 6% 0 8% 4%;
    z-index: -1;
    background-image: radial-gradient(rgba(20, 63, 51, 0.16) 1.2px, transparent 1.2px);
    background-size: 18px 18px;
    opacity: 0.55;
    -webkit-mask-image: radial-gradient(circle at 50% 50%, #000 25%, transparent 72%);
    mask-image: radial-gradient(circle at 50% 50%, #000 25%, transparent 72%);
}
.float-card {
    position: absolute;
    background: rgba(255, 255, 255, 0.96);
    border: 1px solid rgba(20, 63, 51, 0.08);
    border-radius: 20px;
    box-shadow: 0 22px 46px rgba(18, 61, 50, 0.13);
    padding: 1rem 1.1rem;
    backdrop-filter: blur(6px);
}
.mini-eyebrow {
    font-size: 0.64rem;
    font-weight: 800;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--accent-deep);
    margin-bottom: 0.45rem;
}
.card-scan {
    top: 8px;
    left: 0;
    width: 59%;
    transform: rotate(-2.2deg);
    z-index: 1;
}
.scan-title {
    font-weight: 800;
    font-size: 1.02rem;
    color: var(--forest-deep);
    margin-bottom: 0.65rem;
    letter-spacing: -0.02em;
}
.chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
}
.chip {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.36rem 0.7rem;
    border-radius: 999px;
    background: var(--sage);
    color: var(--forest);
    font-size: 0.8rem;
    font-weight: 650;
    white-space: nowrap;
}
.chip.chip-warm { background: var(--accent-soft); color: var(--accent-deep); }
.chip.chip-gold { background: var(--gold-soft); color: #8A5A0B; }

.card-recipe {
    top: 148px;
    right: 0;
    width: 66%;
    transform: rotate(1.6deg);
    z-index: 2;
}
.rc-top { display: flex; align-items: center; justify-content: space-between; gap: 0.6rem; }
.rc-top .mini-eyebrow { margin-bottom: 0; }
.match-pill {
    padding: 0.2rem 0.6rem;
    border-radius: 999px;
    background: var(--forest);
    color: #F3F8EF;
    font-size: 0.7rem;
    font-weight: 800;
    white-space: nowrap;
}
.rc-title {
    font-family: var(--font-display);
    font-size: 1.32rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--forest-deep);
    margin: 0.5rem 0 0.55rem;
    line-height: 1.15;
}
.rc-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem 0.8rem;
    color: var(--muted);
    font-size: 0.78rem;
    font-weight: 600;
    margin-bottom: 0.7rem;
}
.match-bar {
    height: 8px;
    border-radius: 99px;
    background: var(--sage);
    overflow: hidden;
    margin-bottom: 0.75rem;
}
.match-bar span {
    display: block;
    height: 100%;
    border-radius: 99px;
    background: linear-gradient(90deg, var(--forest-soft), #4E9C7A);
}
.rc-steps { display: flex; align-items: center; gap: 0.35rem; }
.rc-steps > span {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: var(--accent-soft);
    color: var(--accent-deep);
    display: grid;
    place-items: center;
    font-size: 0.7rem;
    font-weight: 800;
}
.rc-steps em { font-style: normal; color: var(--muted); font-size: 0.78rem; margin-left: 0.3rem; font-weight: 600; }

.card-list {
    bottom: 12px;
    left: 2%;
    width: 50%;
    transform: rotate(-1.4deg);
    z-index: 3;
}
.list-row {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    font-size: 0.86rem;
    font-weight: 600;
    color: var(--ink);
    padding: 0.28rem 0;
}
.list-row.done { color: var(--muted); text-decoration: line-through; text-decoration-color: rgba(94, 113, 104, 0.5); }
.list-row .tick {
    width: 18px;
    height: 18px;
    border-radius: 6px;
    border: 1.5px solid #C7D5CB;
    display: grid;
    place-items: center;
    font-size: 0.65rem;
    color: #fff;
    background: transparent;
    flex: 0 0 auto;
}
.list-row.done .tick { background: var(--forest-soft); border-color: var(--forest-soft); }
.float-badge {
    position: absolute;
    right: 4%;
    bottom: 2px;
    z-index: 4;
    background: var(--forest-deep);
    color: #F6F2E7;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.01em;
    padding: 0.48rem 0.85rem;
    border-radius: 999px;
    box-shadow: 0 12px 24px rgba(11, 43, 35, 0.24);
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
}
.float-badge .dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--gold);
    box-shadow: 0 0 0 3px rgba(241, 184, 75, 0.22);
}

/* ---------- Sections ---------- */
.lp-section { margin-top: 5.5rem; scroll-margin-top: 84px; }
.lp-section-head {
    max-width: 680px;
    margin: 0 auto 2.3rem;
    text-align: center;
}
.lp-section-head .eyebrow { justify-content: center; }
.lp-section-head .eyebrow::before { display: none; }
.lp-section-title {
    font-family: var(--font-display) !important;
    font-weight: 600 !important;
    font-size: clamp(1.95rem, 3.3vw, 2.85rem) !important;
    line-height: 1.08 !important;
    letter-spacing: -0.03em !important;
    color: var(--forest-deep) !important;
    margin: 0.7rem 0 0.75rem !important;
    padding: 0 !important;
}
.lp-section-sub {
    color: var(--muted);
    font-size: 1rem;
    line-height: 1.65;
    margin: 0 auto;
    max-width: 540px;
}

.feature-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.2rem;
}
.feature-card {
    display: flex;
    flex-direction: column;
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 24px;
    padding: 1.6rem 1.5rem 1.45rem;
    box-shadow: var(--shadow-soft);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    position: relative;
    overflow: hidden;
}
.feature-card:hover { transform: translateY(-5px); box-shadow: var(--shadow-hover); }
.feature-icon {
    width: 50px;
    height: 50px;
    border-radius: 15px;
    display: grid;
    place-items: center;
    margin-bottom: 1.1rem;
    background: var(--sage);
    color: var(--forest);
}
.feature-icon svg { width: 24px; height: 24px; }
.feature-card:nth-child(2) .feature-icon { background: var(--accent-soft); color: var(--accent-deep); }
.feature-card:nth-child(3) .feature-icon { background: var(--gold-soft); color: #9A650E; }
.feature-card h3 {
    font-family: var(--font-display);
    font-size: 1.38rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--forest-deep);
    margin: 0 0 0.5rem;
    line-height: 1.18;
}
.feature-card p {
    color: var(--muted);
    font-size: 0.94rem;
    line-height: 1.62;
    margin: 0 0 1.25rem;
}
.feature-visual {
    margin-top: auto;
    background: #FAFBF7;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 0.85rem 0.9rem;
}
.fv-drop {
    border: 1.5px dashed #B9CFC0;
    border-radius: 12px;
    padding: 0.7rem;
    text-align: center;
    color: var(--muted);
    font-size: 0.8rem;
    font-weight: 600;
    margin-top: 0.6rem;
}
.fv-recipe-top { display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; font-size: 0.82rem; font-weight: 700; color: var(--forest-deep); }
.fv-recipe-top span:last-child { color: var(--accent-deep); font-size: 0.74rem; }
.fv-bar { height: 7px; border-radius: 99px; background: var(--sage); margin-top: 0.55rem; overflow: hidden; }
.fv-bar span { display: block; height: 100%; border-radius: 99px; background: linear-gradient(90deg, var(--accent), var(--gold)); }
.fv-row { display: flex; align-items: center; justify-content: space-between; gap: 0.5rem; font-size: 0.82rem; font-weight: 600; color: var(--ink); padding: 0.2rem 0; }
.fv-row i { width: 16px; height: 16px; border-radius: 5px; border: 1.5px solid #C7D5CB; display: inline-block; flex: 0 0 auto; }
.fv-row.on { color: var(--muted); }
.fv-row.on .l { color: var(--muted); }
.fv-row.on i { background: var(--forest-soft); border-color: var(--forest-soft); }
.fv-row .l { display: inline-flex; align-items: center; gap: 0.5rem; }
.fv-row em { font-style: normal; color: var(--muted); font-weight: 500; font-size: 0.75rem; }

/* How it works */
.how-grid {
    display: grid;
    grid-template-columns: 1.05fr 0.95fr;
    gap: 1.4rem;
    align-items: stretch;
}
.steps-panel {
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 26px;
    padding: 1.1rem 1.5rem;
    box-shadow: var(--shadow-soft);
    display: flex;
    flex-direction: column;
    justify-content: center;
}
.how-step {
    display: flex;
    align-items: flex-start;
    gap: 1rem;
    padding: 1.1rem 0;
    border-bottom: 1px solid var(--line);
}
.how-step:last-child { border-bottom: none; }
.how-num {
    width: 42px;
    height: 42px;
    border-radius: 14px;
    background: var(--sage);
    color: var(--forest);
    display: grid;
    place-items: center;
    font-family: var(--font-display);
    font-weight: 600;
    font-size: 1.05rem;
    flex: 0 0 auto;
}
.how-step:nth-child(2) .how-num { background: var(--accent-soft); color: var(--accent-deep); }
.how-step:nth-child(3) .how-num { background: var(--gold-soft); color: #8A5A0B; }
.how-step h4 {
    margin: 0.1rem 0 0.28rem;
    font-size: 1.06rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: var(--forest-deep);
}
.how-step p { margin: 0; color: var(--muted); font-size: 0.92rem; line-height: 1.58; }

.promise-panel {
    position: relative;
    overflow: hidden;
    border-radius: 26px;
    padding: 2rem 1.9rem;
    background:
        radial-gradient(340px 240px at 100% 0%, rgba(241, 184, 75, 0.18), transparent 64%),
        linear-gradient(150deg, #17493B 0%, #0D3027 68%, #0A2620 100%);
    color: #F4F1E8;
    box-shadow: 0 24px 50px rgba(11, 43, 35, 0.22);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.promise-panel::after {
    content: "";
    position: absolute;
    width: 210px;
    height: 210px;
    right: -80px;
    bottom: -90px;
    border-radius: 50%;
    border: 38px solid rgba(255, 255, 255, 0.045);
}
.promise-eyebrow {
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #F1B84B;
    margin-bottom: 0.85rem;
}
.promise-panel h3 {
    font-family: var(--font-display);
    font-weight: 600;
    font-size: clamp(1.5rem, 2.4vw, 1.95rem);
    line-height: 1.16;
    letter-spacing: -0.02em;
    margin: 0 0 1.3rem;
    color: #FBF8F0;
}
.promise-list { list-style: none; padding: 0; margin: 0; display: grid; gap: 0.8rem; position: relative; z-index: 1; }
.promise-list li { display: flex; align-items: flex-start; gap: 0.7rem; font-size: 0.94rem; line-height: 1.45; color: #DDE9E0; }
.promise-list .ptick {
    width: 22px;
    height: 22px;
    border-radius: 50%;
    background: rgba(241, 184, 75, 0.18);
    border: 1px solid rgba(241, 184, 75, 0.45);
    color: #F6CE7C;
    display: grid;
    place-items: center;
    flex: 0 0 auto;
    margin-top: 1px;
}
.promise-list .ptick svg { width: 11px; height: 11px; }
.promise-foot {
    margin-top: 1.6rem;
    padding-top: 1rem;
    border-top: 1px solid rgba(255, 255, 255, 0.12);
    font-size: 0.82rem;
    color: #A9C2B5;
    position: relative;
    z-index: 1;
}

/* Screens / responsive section */
.screens-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2.6rem;
    align-items: center;
}
.screens-copy .eyebrow { margin-bottom: 0.2rem; }
.screens-copy h2 {
    font-family: var(--font-display);
    font-weight: 600;
    font-size: clamp(1.9rem, 3vw, 2.65rem);
    line-height: 1.1;
    letter-spacing: -0.03em;
    color: var(--forest-deep);
    margin: 0.65rem 0 0.9rem;
}
.screens-copy > p { color: var(--muted); font-size: 0.98rem; line-height: 1.68; margin: 0 0 1.25rem; }
.screen-points { list-style: none; padding: 0; margin: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 0.75rem; }
.screen-points li {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    background: rgba(255, 255, 255, 0.72);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 0.7rem 0.8rem;
    font-size: 0.86rem;
    font-weight: 650;
    color: var(--ink);
    line-height: 1.3;
}
.screen-points .sp-ic {
    width: 30px;
    height: 30px;
    border-radius: 9px;
    background: var(--sage);
    color: var(--forest);
    display: grid;
    place-items: center;
    flex: 0 0 auto;
}
.screen-points .sp-ic svg { width: 15px; height: 15px; }

.devices {
    position: relative;
    min-height: 350px;
    display: flex;
    align-items: flex-end;
    justify-content: center;
}
.browser-mock {
    width: 86%;
    margin-right: 8%;
    background: #fff;
    border: 1px solid var(--line);
    border-radius: 18px;
    box-shadow: 0 24px 50px rgba(18, 61, 50, 0.13);
    overflow: hidden;
}
.browser-bar {
    display: flex;
    align-items: center;
    gap: 5px;
    padding: 0.55rem 0.75rem;
    background: #F4F2EA;
    border-bottom: 1px solid var(--line);
}
.browser-bar .bdot { width: 7px; height: 7px; border-radius: 50%; background: #D8D3C4; }
.browser-bar .bdot:nth-child(1) { background: #E9A28B; }
.browser-bar .bdot:nth-child(2) { background: #EFCB83; }
.browser-bar .bdot:nth-child(3) { background: #A9CDB0; }
.browser-bar .burl {
    margin-left: 0.5rem;
    background: #fff;
    border-radius: 99px;
    font-size: 0.55rem;
    color: var(--muted);
    padding: 0.15rem 0.55rem;
    flex: 1;
    max-width: 190px;
    white-space: nowrap;
    overflow: hidden;
}
.browser-body { padding: 1rem 1.05rem 1.1rem; }
.b-line { height: 7px; border-radius: 99px; background: #E4ECE4; margin-bottom: 0.5rem; }
.b-line.big { height: 13px; background: #C7DBCC; }
.b-line.accent { background: #F2B9A4; }
.w30 { width: 30%; } .w40 { width: 40%; } .w50 { width: 50%; } .w55 { width: 55%; } .w70 { width: 70%; } .w80 { width: 80%; }
.b-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.6rem; margin-top: 0.8rem; }
.b-card { border: 1px solid var(--line); border-radius: 10px; padding: 0.6rem; background: #FBFCF9; }
.b-chip { display: inline-block; width: 24px; height: 8px; border-radius: 99px; background: #D5E6DA; margin-right: 3px; }
.b-chip.warm { background: #F8D6C7; }

.phone-mock {
    position: absolute;
    right: 0;
    bottom: -12px;
    width: 142px;
    background: #17332B;
    border-radius: 26px;
    padding: 7px;
    box-shadow: 0 26px 48px rgba(11, 43, 35, 0.28);
    border: 1px solid rgba(255, 255, 255, 0.08);
}
.phone-screen {
    background: var(--cream);
    border-radius: 20px;
    overflow: hidden;
    padding: 0.7rem 0.6rem 0.75rem;
    min-height: 240px;
}
.phone-notch {
    width: 42px;
    height: 4px;
    border-radius: 99px;
    background: #0B211B;
    margin: 0 auto 3px;
}
.p-nav { display: flex; align-items: center; gap: 4px; font-size: 0.5rem; font-weight: 800; color: var(--forest-deep); margin-bottom: 0.6rem; }
.p-nav i { width: 13px; height: 13px; border-radius: 4px; background: var(--forest); display: inline-block; }
.p-tabs { display: flex; gap: 3px; background: #fff; border: 1px solid var(--line); border-radius: 8px; padding: 2px; margin-bottom: 0.55rem; }
.p-tabs span { flex: 1; text-align: center; font-size: 0.42rem; font-weight: 700; color: var(--muted); padding: 4px 0; border-radius: 6px; white-space: nowrap; letter-spacing: -0.01em; }
.p-tabs span.on { background: var(--forest); color: #fff; }
.p-card { background: #fff; border: 1px solid var(--line); border-radius: 12px; padding: 0.55rem; }
.p-card .b-line { margin-bottom: 0.38rem; }
.p-btn { margin-top: 0.55rem; background: var(--accent); color: #fff; text-align: center; font-size: 0.5rem; font-weight: 700; border-radius: 99px; padding: 5px 4px; }
.p-stat { display: flex; gap: 4px; margin-top: 0.5rem; }
.p-stat span { flex: 1; background: #fff; border: 1px solid var(--line); border-radius: 8px; padding: 4px 3px; text-align: center; font-size: 0.46rem; font-weight: 800; color: var(--forest-deep); }

/* FAQ */
.faq-wrap { max-width: 780px; margin: 0 auto; display: grid; gap: 0.7rem; }
.faq-item {
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 0 1.15rem;
    box-shadow: 0 6px 18px rgba(18, 61, 50, 0.04);
}
.faq-item summary {
    list-style: none;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding: 1.05rem 0;
    font-weight: 700;
    font-size: 0.98rem;
    color: var(--forest-deep);
}
.faq-item summary::-webkit-details-marker { display: none; }
.faq-plus {
    width: 26px;
    height: 26px;
    border-radius: 50%;
    background: var(--sage);
    color: var(--forest);
    display: grid;
    place-items: center;
    font-size: 1.05rem;
    font-weight: 500;
    flex: 0 0 auto;
    transition: transform 0.2s ease, background 0.2s ease, color 0.2s ease;
}
.faq-item[open] .faq-plus { transform: rotate(45deg); background: var(--accent); color: #fff; }
.faq-item p {
    margin: -0.15rem 0 1.05rem;
    color: var(--muted);
    font-size: 0.93rem;
    line-height: 1.65;
    max-width: 92%;
}
.faq-item a { color: var(--accent-deep) !important; font-weight: 600; }

/* CTA band */
.st-key-lp_cta {
    margin-top: 5.5rem;
    position: relative;
    overflow: hidden;
    border-radius: 32px;
    padding: 3.2rem 2rem 2.9rem;
    background:
        radial-gradient(360px 260px at 92% 8%, rgba(241, 184, 75, 0.22), transparent 64%),
        radial-gradient(320px 240px at 4% 100%, rgba(226, 104, 69, 0.24), transparent 64%),
        linear-gradient(145deg, #17493B 0%, #0D3027 70%, #0A2620 100%);
    box-shadow: 0 28px 60px rgba(11, 43, 35, 0.24);
    text-align: center;
    gap: 0.4rem;
}
.st-key-lp_cta::after {
    content: "";
    position: absolute;
    width: 260px;
    height: 260px;
    left: -120px;
    top: -130px;
    border-radius: 50%;
    border: 44px solid rgba(255, 255, 255, 0.04);
    pointer-events: none;
}
.cta-eyebrow {
    color: #F3BE58;
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 0.16em;
    text-transform: uppercase;
}
.cta-title {
    font-family: var(--font-display) !important;
    font-weight: 600 !important;
    font-size: clamp(2rem, 3.6vw, 3rem) !important;
    line-height: 1.08 !important;
    letter-spacing: -0.03em !important;
    color: #FBF8F0 !important;
    margin: 0.75rem auto 0.85rem !important;
    max-width: 620px;
    padding: 0 !important;
}
.cta-sub {
    color: #C6D9CD;
    font-size: 1rem;
    line-height: 1.6;
    max-width: 470px;
    margin: 0 auto 0.9rem !important;
}
.st-key-lp_cta [data-testid="stMarkdownContainer"] { text-align: center !important; }
.cta-eyebrow, .cta-title, .cta-sub { text-align: center !important; }
.st-key-lp_cta [data-testid="stElementContainer"] { width: 100% !important; }
.st-key-lp_cta .stButton {
    width: 100% !important;
    display: flex;
    justify-content: center;
    position: relative;
    z-index: 2;
    margin-top: 0.3rem;
}
.st-key-lp_cta .stButton button {
    width: fit-content;
    min-height: 3.2rem;
    padding: 0.7rem 1.8rem;
    background: #F9F4E8 !important;
    border: 1px solid #F9F4E8 !important;
    color: var(--forest-deep) !important;
    box-shadow: 0 16px 34px rgba(0, 0, 0, 0.22) !important;
}
.st-key-lp_cta .stButton button:hover {
    background: #FFFFFF !important;
    border-color: #FFFFFF !important;
    color: var(--forest-deep) !important;
}

.lp-footer {
    margin-top: 3.2rem;
    padding: 1.6rem 0 0.5rem;
    border-top: 1px solid var(--line);
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
}
.lp-footer-left { display: flex; flex-direction: column; gap: 0.35rem; }
.lp-footer-note { color: var(--muted); font-size: 0.8rem; max-width: 420px; line-height: 1.5; }
.lp-footer-links { display: flex; flex-wrap: wrap; gap: 1.2rem; }
.lp-footer-links a {
    color: var(--muted) !important;
    text-decoration: none !important;
    font-size: 0.84rem;
    font-weight: 600;
}
.lp-footer-links a:hover { color: var(--forest) !important; }
"""

# =========================================================
# APP WORKSPACE
# =========================================================
APP_CSS = r"""
.st-key-appbar {
    position: sticky;
    top: 0;
    z-index: 500;
    margin: 0 -2rem;
    padding: 0.7rem 2rem;
    background: rgba(250, 246, 238, 0.88);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-bottom: 1px solid rgba(222, 229, 220, 0.75);
}
.st-key-appbar .stMarkdown, .st-key-appbar .stMarkdown > div { height: auto !important; min-height: 0 !important; }
.st-key-appbar [data-testid="stHorizontalBlock"] { align-items: center; gap: 0.5rem; flex-wrap: nowrap !important; }
.ws-brand { display: flex; align-items: center; gap: 0.6rem; white-space: nowrap; overflow: hidden; height: 34px; }
.ws-brand .brand-mark { width: 33px; height: 33px; border-radius: 10px; }
.ws-brand .brand-mark svg { width: 18px; height: 18px; }
.ws-brand-text { display: flex; flex-direction: column; line-height: 1.08; }
.ws-brand-name { font-size: 0.99rem; font-weight: 800; letter-spacing: -0.03em; color: var(--ink); }
.ws-brand-sub {
    font-size: 0.64rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--muted);
}
.st-key-appbar .stButton button,
.st-key-appbar [data-testid="stPopover"] button {
    min-height: 2.55rem !important;
    padding: 0.4rem 0.65rem !important;
    font-size: 0.84rem !important;
    width: 100%;
    white-space: nowrap;
    box-shadow: none !important;
    gap: 0.3rem;
}
.st-key-appbar [data-testid="stPopover"] button { background: var(--paper) !important; }
.st-key-appbar [data-testid="stPopover"] button:hover { background: #F3F8F3 !important; }

.ws-intro { margin-top: 2rem; }
.ws-title {
    font-family: var(--font-display) !important;
    font-weight: 600 !important;
    font-size: clamp(2rem, 3.6vw, 2.9rem) !important;
    line-height: 1.06 !important;
    letter-spacing: -0.03em !important;
    color: var(--forest-deep) !important;
    margin: 0.55rem 0 0.45rem !important;
    padding: 0 !important;
}
.ws-title em { font-style: italic; color: var(--accent); }
.ws-sub {
    color: var(--muted);
    font-size: 1rem;
    line-height: 1.6;
    max-width: 570px;
    margin: 0;
}

/* Workspace tab switcher (st.segmented_control) */
.st-key-ws_nav { margin-top: 1.35rem; }
.st-key-ws_nav [data-testid="stButtonGroup"] { width: 100%; }
.st-key-ws_nav [data-testid="stButtonGroup"] > div {
    display: flex !important;
    gap: 0.35rem !important;
    width: 100%;
    background: rgba(255, 255, 255, 0.78);
    border: 1px solid var(--line);
    border-radius: 999px;
    padding: 0.32rem;
    box-shadow: 0 8px 22px rgba(18, 61, 50, 0.05);
}
.st-key-ws_nav [data-testid="stButtonGroup"] button {
    flex: 1 1 0;
    min-height: 2.65rem;
    padding: 0.45rem 0.85rem;
    border: none !important;
    border-radius: 999px !important;
    background: transparent !important;
    color: var(--muted) !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    white-space: nowrap;
    box-shadow: none !important;
    width: auto !important;
}
.st-key-ws_nav [data-testid="stButtonGroup"] button:hover {
    color: var(--forest) !important;
    background: rgba(230, 239, 232, 0.7) !important;
}
.st-key-ws_nav [data-testid="stButtonGroup"] button[aria-selected="true"],
.st-key-ws_nav [data-testid="stButtonGroup"] button[data-selected="true"],
.st-key-ws_nav [data-testid="stButtonGroup"] button[aria-checked="true"] {
    background: var(--forest) !important;
    color: #FBF7EE !important;
    box-shadow: 0 8px 18px rgba(20, 63, 51, 0.2) !important;
}

/* Input cards */
.st-key-scan_input,
.st-key-finder_input,
.st-key-shopping_input {
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 24px;
    padding: 1.45rem 1.5rem;
    box-shadow: var(--shadow-soft);
    gap: 0.85rem;
}
.card-head { display: flex; align-items: flex-start; gap: 0.85rem; }
.ch-icon {
    width: 44px;
    height: 44px;
    border-radius: 14px;
    display: grid;
    place-items: center;
    flex: 0 0 auto;
    background: var(--sage);
    color: var(--forest);
}
.ch-icon svg { width: 21px; height: 21px; }
.ch-icon.warm { background: var(--accent-soft); color: var(--accent-deep); }
.ch-icon.gold { background: var(--gold-soft); color: #8F5E0C; }
.card-head h3 {
    font-family: var(--font-display);
    font-size: 1.36rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    line-height: 1.15;
    margin: 0 0 0.28rem;
    color: var(--forest-deep);
}
.card-head p { color: var(--muted); font-size: 0.9rem; line-height: 1.5; margin: 0; }

.tips-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 0.55rem;
    margin-top: 0.15rem;
}
.tip {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    background: #FAFBF7;
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 0.55rem 0.7rem;
    font-size: 0.78rem;
    color: var(--muted);
    font-weight: 600;
    line-height: 1.3;
}
.tip b { color: var(--forest); font-weight: 700; display: block; font-size: 0.8rem; }
.tip .tip-ic {
    width: 26px;
    height: 26px;
    border-radius: 8px;
    background: var(--sage);
    color: var(--forest);
    display: grid;
    place-items: center;
    flex: 0 0 auto;
}
.tip .tip-ic svg { width: 13px; height: 13px; }

/* Connect Gemini callout */
.st-key-connect_card {
    margin-top: 1.25rem;
    background: linear-gradient(135deg, #FFF8F2 0%, #FDF1E7 100%);
    border: 1px solid #F3D4C2;
    border-radius: 24px;
    padding: 1.4rem 1.5rem;
    gap: 0.75rem;
    box-shadow: 0 14px 34px rgba(194, 78, 46, 0.08);
}
.st-key-connect_card h3 {
    font-family: var(--font-display);
    font-size: 1.35rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--forest-deep);
    margin: 0 0 0.25rem;
}
.st-key-connect_card p { color: var(--muted); font-size: 0.9rem; line-height: 1.55; margin: 0; }
.st-key-connect_card a { color: var(--accent-deep) !important; font-weight: 700; }

/* Workspace panels */
.ws-panel { margin-top: 1.3rem; }
.results-head { margin: 0.6rem 0 0.85rem; }
.results-title {
    font-family: var(--font-display) !important;
    font-weight: 600 !important;
    font-size: 1.85rem !important;
    line-height: 1.12 !important;
    letter-spacing: -0.025em !important;
    color: var(--forest-deep) !important;
    margin: 0.35rem 0 0 !important;
    padding: 0 !important;
}
.section-mini {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 0.75rem;
    margin: 1.2rem 0 0.7rem;
    flex-wrap: wrap;
}
.section-mini h3 {
    font-family: var(--font-display);
    font-size: 1.35rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--forest-deep);
    margin: 0;
}
.section-mini > span { color: var(--muted); font-size: 0.82rem; font-weight: 500; }
.section-mini [data-testid="stHeadingWithActionElements"] { margin: 0; }

/* Detected ingredients */
.detected-card {
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 20px;
    padding: 1.05rem 1.2rem 1.15rem;
    box-shadow: var(--shadow-soft);
}
.detected-head {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.7rem;
    font-size: 0.8rem;
    font-weight: 800;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--muted);
}
.count-pill {
    background: var(--forest);
    color: #F7F3E8;
    border-radius: 99px;
    font-size: 0.68rem;
    padding: 0.12rem 0.5rem;
    letter-spacing: 0;
}
.detected-card .chip { font-size: 0.86rem; padding: 0.45rem 0.8rem; }

/* Stats */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
    gap: 0.75rem;
    margin: 0.2rem 0 0.9rem;
}
.stat-tile {
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 0.95rem 1.05rem;
    box-shadow: 0 8px 22px rgba(18, 61, 50, 0.05);
}
.stat-value {
    font-family: var(--font-display);
    font-size: 1.72rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--forest-deep);
    line-height: 1.05;
}
.stat-value small { font-family: var(--font-body); font-size: 0.78rem; font-weight: 700; color: var(--muted); margin-left: 0.15rem; }
.stat-label {
    margin-top: 0.3rem;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--muted);
}
.source-line {
    display: inline-flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.35rem;
    background: var(--sage);
    color: var(--forest);
    border-radius: 999px;
    padding: 0.42rem 0.85rem;
    font-size: 0.82rem;
    font-weight: 600;
    line-height: 1.35;
    margin: 0 0 0.7rem;
}
.source-line strong { font-weight: 800; }

/* Recipe cards */
[class*="st-key-rcard_"] {
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 24px;
    padding: 1.4rem 1.45rem 1.45rem;
    box-shadow: var(--shadow-soft);
    gap: 0.95rem;
    transition: box-shadow 0.2s ease, transform 0.2s ease;
}
[class*="st-key-rcard_"]:hover { box-shadow: var(--shadow-hover); }
.recipe-top { display: flex; align-items: flex-start; gap: 0.85rem; }
.recipe-index {
    width: 42px;
    height: 42px;
    border-radius: 14px;
    background: var(--accent-soft);
    color: var(--accent-deep);
    display: grid;
    place-items: center;
    font-family: var(--font-display);
    font-weight: 600;
    font-size: 1.02rem;
    flex: 0 0 auto;
}
.recipe-title {
    font-family: var(--font-display) !important;
    font-weight: 600 !important;
    font-size: 1.36rem !important;
    line-height: 1.16 !important;
    letter-spacing: -0.02em !important;
    color: var(--forest-deep) !important;
    margin: 0.1rem 0 0.55rem !important;
    padding: 0 !important;
}
.pill-row { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.pill {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    padding: 0.32rem 0.68rem;
    border-radius: 999px;
    background: var(--sage);
    color: var(--forest);
    font-size: 0.76rem;
    font-weight: 700;
    white-space: nowrap;
    line-height: 1.2;
}
.pill.pill-warm { background: var(--accent-soft); color: var(--accent-deep); }
.pill.pill-gold { background: var(--gold-soft); color: #8A5A0B; }
.mini-label {
    font-size: 0.67rem;
    font-weight: 800;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 0.45rem;
}
[class*="st-key-needbox_"] {
    background: #F8FAF5;
    border: 1px solid #EDF1E9;
    border-radius: 16px;
    padding: 0.9rem 1rem 0.8rem;
    gap: 0.1rem;
    height: 100%;
}
[class*="st-key-needbox_"] [data-testid="stCheckbox"] { min-height: 1.9rem; margin: 0; }
[class*="st-key-needbox_"] [data-testid="stCheckbox"] label { padding: 0.1rem 0; }
.need-empty {
    display: flex;
    align-items: center;
    gap: 0.45rem;
    background: #EAF4EC;
    color: var(--forest);
    border-radius: 12px;
    padding: 0.55rem 0.75rem;
    font-size: 0.86rem;
    font-weight: 650;
}
.need-empty svg { width: 15px; height: 15px; flex: 0 0 auto; }
.step-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 0.62rem; }
.step-list li { display: flex; align-items: flex-start; gap: 0.65rem; }
.step-n {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: var(--forest);
    color: #F8F4E9;
    display: grid;
    place-items: center;
    font-size: 0.7rem;
    font-weight: 800;
    flex: 0 0 auto;
    margin-top: 0.1rem;
}
.step-text { font-size: 0.9rem; line-height: 1.55; color: var(--ink); }

/* Shopping list / menu result */
.st-key-menu_result_card {
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 24px;
    padding: 1.55rem 1.55rem 1.5rem;
    box-shadow: var(--shadow-soft);
    gap: 0.75rem;
    margin-top: 1.3rem;
}
.menu-title {
    font-family: var(--font-display) !important;
    font-weight: 600 !important;
    font-size: clamp(1.6rem, 2.6vw, 2.1rem) !important;
    line-height: 1.12 !important;
    letter-spacing: -0.025em !important;
    color: var(--forest-deep) !important;
    margin: 0.35rem 0 0.6rem !important;
    padding: 0 !important;
}
.menu-meta { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 0.35rem; }
.st-key-shop_items {
    background: #F8FAF5;
    border: 1px solid #EDF1E9;
    border-radius: 16px;
    padding: 0.9rem 1rem 0.8rem;
    gap: 0.1rem;
}
.st-key-shop_items [data-testid="stCheckbox"] { min-height: 2rem; margin: 0; }
.st-key-shop_items [data-testid="stCheckbox"] label { padding: 0.12rem 0; font-size: 0.95rem; }
.card-divider { border: none; border-top: 1px solid var(--line); margin: 0.9rem 0 0.2rem; }
.st-key-menu_result_card [data-testid="stDownloadButton"] { margin-top: 0.15rem; }

/* Recipe/preview image */
.stApp [data-testid="stImage"] img { border-radius: 16px; box-shadow: 0 12px 28px rgba(18, 61, 50, 0.1); }
.scan-preview-caption { color: var(--muted); font-size: 0.8rem; font-weight: 600; margin-top: 0.35rem; }

/* Popover preference bits */
.pref-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    background: #EAF4EC;
    color: var(--forest);
    border-radius: 999px;
    padding: 0.35rem 0.75rem;
    font-size: 0.78rem;
    font-weight: 700;
}
.pref-badge::before { content: ""; width: 7px; height: 7px; border-radius: 50%; background: #3E9B6F; }
.pref-note { color: var(--muted); font-size: 0.8rem; line-height: 1.45; margin: 0; }

/* Language switch + result language notice */
.lang-note {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    margin: 0.15rem 0 0.7rem;
    padding: 0.55rem 0.85rem;
    border-radius: 12px;
    background: var(--gold-soft);
    border: 1px solid #F0D9A6;
    color: #6E4A0B;
    font-size: 0.84rem;
    font-weight: 600;
    line-height: 1.55;
}

/* Voice input */
.st-key-voice_recipes_box,
.st-key-voice_dish_box {
    background: #FBFCF8;
    border: 1.5px dashed #B9CFC0;
    border-radius: 18px;
    padding: 0.8rem 0.9rem 0.75rem;
    gap: 0.35rem;
    margin-top: 0.1rem;
}
.voice-title { font-size: 0.9rem; font-weight: 700; color: var(--forest); line-height: 1.5; }
.voice-hint { color: var(--muted); font-size: 0.8rem; line-height: 1.55; }
.voice-note {
    border-radius: 12px;
    padding: 0.5rem 0.7rem;
    font-size: 0.84rem;
    font-weight: 600;
    line-height: 1.55;
}
.voice-note.ok { background: var(--sage); color: var(--forest); }
.voice-note.err { background: var(--accent-soft); color: var(--accent-deep); }
.stApp [data-testid="stAudioInput"] button {
    border-radius: 999px !important;
    min-height: 2.6rem !important;
    padding: 0.4rem 1rem !important;
    font-weight: 700 !important;
    background: var(--forest) !important;
    border: 1px solid var(--forest) !important;
    color: #FBF7EE !important;
    box-shadow: none !important;
}
.stApp [data-testid="stAudioInput"] button:hover {
    background: var(--forest-deep) !important;
    border-color: var(--forest-deep) !important;
}
.stApp [data-testid="stAudioInput"] button p,
.stApp [data-testid="stAudioInput"] button span { color: #FBF7EE !important; }
.stApp [data-testid="stAudioInput"] audio { max-width: 100%; }

/* =========================================================
   RESPONSIVE
   ========================================================= */
@media (max-width: 920px) {
    .st-key-hero_cols [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; }
    .st-key-hero_cols [data-testid="stColumn"] {
        flex: 1 1 100% !important;
        width: 100% !important;
        min-width: 100% !important;
    }
    .hero-stage {
        min-height: 0;
        display: flex;
        flex-direction: column;
        gap: 0.75rem;
        margin-top: 1.1rem;
        padding: 0.4rem 0 0.6rem;
    }
    .hero-stage .float-card { position: static !important; width: 100% !important; transform: none !important; }
    .hero-stage .float-badge { position: static; align-self: flex-start; }
    .stage-dots { inset: 0; }
    .blob-a { width: 240px; height: 240px; right: -40px; top: 10px; }
    .blob-b { width: 150px; height: 150px; left: -30px; bottom: 20px; }
    .lp-hero-title em { white-space: normal; }
    .st-key-hero_cta { max-width: 100%; }
    .feature-grid { grid-template-columns: 1fr; }
    .how-grid { grid-template-columns: 1fr; }
    .screens-grid { grid-template-columns: 1fr; gap: 2rem; }
    .lp-section { margin-top: 3.6rem; }
    .st-key-lp_cta { margin-top: 3.6rem; padding: 2.5rem 1.4rem 2.3rem; border-radius: 26px; }
    .lp-footer { justify-content: flex-start; }
}

@media (max-width: 860px) {
    .lp-links { display: none; }
    .st-key-lp_nav { padding: 0.6rem 1rem; margin: 0 -1rem; }
    .st-key-lp_nav [data-testid="stHorizontalBlock"] { gap: 0.45rem !important; flex-wrap: nowrap !important; }
    .st-key-lp_nav [data-testid="stColumn"]:first-child {
        flex: 1 1 auto !important;
        width: auto !important;
        min-width: 0 !important;
    }
    .st-key-lp_nav [data-testid="stColumn"]:not(:first-child) {
        flex: 0 0 auto !important;
        width: auto !important;
        min-width: 0 !important;
        display: flex;
        align-items: center;
    }
    .st-key-lp_nav .stButton button {
        min-height: 2.4rem !important;
        padding: 0.38rem 0.72rem !important;
        font-size: 0.82rem !important;
        gap: 0.22rem !important;
    }
    .st-key-lp_nav .st-key-landing_lang_toggle button { padding: 0.38rem 0.62rem !important; }
}

@media (max-width: 760px) {
    .stApp [data-testid="stMainBlockContainer"] { padding: 0 1rem 3.2rem !important; }
    [class*="st-key-rcard_"] [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; }
    [class*="st-key-rcard_"] [data-testid="stColumn"] {
        flex: 1 1 100% !important;
        width: 100% !important;
        min-width: 100% !important;
    }
    [class*="st-key-rcard_"] { padding: 1.15rem 1.1rem 1.2rem; border-radius: 20px; }
    .st-key-menu_result_card { padding: 1.2rem 1.1rem 1.15rem; border-radius: 20px; }
    .st-key-scan_preview [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; }
    .st-key-scan_preview [data-testid="stColumn"] {
        flex: 1 1 100% !important;
        width: 100% !important;
        min-width: 100% !important;
    }
    [class*="st-key-rcard_"] [data-testid="stHorizontalBlock"] { gap: 1.15rem !important; }
    .tips-grid .tip:last-child:nth-child(odd) { grid-column: 1 / -1; }
    .st-key-scan_input, .st-key-finder_input, .st-key-shopping_input { padding: 1.15rem 1.1rem; border-radius: 20px; }
    .st-key-connect_card { padding: 1.15rem 1.1rem; border-radius: 20px; }
    .st-key-ws_nav [data-testid="stButtonGroup"] button { font-size: 0.82rem !important; padding: 0.4rem 0.35rem; min-height: 2.55rem; }
    .st-key-ws_nav [data-testid="stButtonGroup"] > div { gap: 0.2rem !important; padding: 0.28rem; }
    .st-key-appbar { padding: 0.55rem 1rem; margin: 0 -1rem; }
}

@media (max-width: 640px) {
    .st-key-ws_nav [data-testid="stButtonGroup"] button p { font-size: 0.78rem !important; }
    .st-key-appbar [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; gap: 0.4rem !important; }
    .st-key-appbar [data-testid="stColumn"]:first-child {
        flex: 1 1 100% !important;
        width: 100% !important;
        min-width: 100% !important;
    }
    .st-key-appbar [data-testid="stColumn"]:not(:first-child) {
        flex: 1 1 0 !important;
        width: auto !important;
        min-width: 0 !important;
        display: flex;
        align-items: center;
    }
    .st-key-appbar [data-testid="stPopoverButton"] > div > div:last-child { display: none !important; }
    .st-key-appbar .stButton button,
    .st-key-appbar [data-testid="stPopover"] button {
        min-height: 2.5rem !important;
        font-size: 0.8rem !important;
        padding: 0.35rem 0.4rem !important;
        gap: 0.18rem !important;
    }
    .ws-intro { margin-top: 1.4rem; }
    .st-key-ws_nav { margin-top: 1rem; }
    .recipe-title { font-size: 1.2rem !important; }
    .card-head h3 { font-size: 1.22rem; }
}

@media (max-width: 560px) {
    .screen-points { grid-template-columns: 1fr; }
    .devices { min-height: 300px; }
    .phone-mock { width: 122px; }
    .p-tabs span { font-size: 0.36rem; letter-spacing: -0.03em; }
    .browser-mock { width: 90%; margin-right: 12%; }
    .lp-section-head { margin-bottom: 1.5rem; }
    .feature-card { padding: 1.3rem 1.2rem; }
    .steps-panel { padding: 0.6rem 1.1rem; border-radius: 22px; }
    .promise-panel { padding: 1.5rem 1.25rem; border-radius: 22px; }
    .lp-hero-title { font-size: clamp(2.25rem, 10.5vw, 2.85rem) !important; }
    .lp-hero-sub { font-size: 0.98rem; }
    .brand-mark { width: 32px; height: 32px; border-radius: 10px; }
    .lp-hero-meta { gap: 0.4rem 0.85rem; }
    .st-key-ws_nav [data-testid="stButtonGroup"] button { font-size: 0.78rem !important; }
    .stat-tile { padding: 0.8rem 0.85rem; }
    .stat-value { font-size: 1.45rem; }
    .recipe-top { gap: 0.65rem; }
    .recipe-index { width: 36px; height: 36px; border-radius: 11px; font-size: 0.9rem; }
    .st-key-lp_nav .brand { font-size: 0.84rem; gap: 0.35rem; min-width: 0; }
    .st-key-lp_nav .brand-ai { display: none; }
    .st-key-lp_nav .brand-mark { width: 27px; height: 27px; border-radius: 8px; }
    .st-key-lp_nav .brand-mark svg { width: 14px; height: 14px; }
    .st-key-lp_nav .stButton button { padding: 0.34rem 0.52rem !important; font-size: 0.74rem !important; }
    .st-key-lp_nav .stButton button [data-testid="stIconMaterial"] { display: none; }
    .st-key-ws_nav [data-testid="stButtonGroup"] button [data-testid="stIconMaterial"] { font-size: 1rem; }
    .st-key-ws_nav [data-testid="stButtonGroup"] button { padding-left: 0.3rem !important; padding-right: 0.3rem !important; }
    .stApp:has(.lang-marker-my) .card-head h3 { font-size: 1.1rem; }
    .stApp:has(.lang-marker-my) .card-head p { line-height: 1.65 !important; }
}
"""

MYANMAR_CSS = r"""
@media (max-width: 400px) {
    .st-key-ws_nav [data-testid="stButtonGroup"] button,
    .st-key-ws_nav [data-testid="stButtonGroup"] button p { font-size: 0.72rem !important; }
    .st-key-ws_nav [data-testid="stButtonGroup"] button { gap: 0.25rem !important; }
    .st-key-lp_nav .brand { font-size: 0.8rem; }
}

/* =========================================================
   MYANMAR (BURMESE) TYPOGRAPHY
   ========================================================= */
.stApp:has(.lang-marker-my) { line-height: 1.75; }
.stApp:has(.lang-marker-my) [data-testid="stMarkdownContainer"],
.stApp:has(.lang-marker-my) input,
.stApp:has(.lang-marker-my) textarea { line-height: 1.7 !important; }
.stApp:has(.lang-marker-my) .lp-hero-title,
.stApp:has(.lang-marker-my) .lp-section-title,
.stApp:has(.lang-marker-my) .ws-title,
.stApp:has(.lang-marker-my) .results-title,
.stApp:has(.lang-marker-my) .menu-title,
.stApp:has(.lang-marker-my) .card-head h3,
.stApp:has(.lang-marker-my) .screens-copy h2,
.stApp:has(.lang-marker-my) .promise-panel h3,
.stApp:has(.lang-marker-my) .how-step h4,
.stApp:has(.lang-marker-my) .feature-card h3,
.stApp:has(.lang-marker-my) .rc-title,
.stApp:has(.lang-marker-my) .scan-title,
.stApp:has(.lang-marker-my) .section-mini h3,
.stApp:has(.lang-marker-my) .recipe-title,
.stApp:has(.lang-marker-my) .cta-title {
    line-height: 1.5 !important;
    letter-spacing: -0.005em !important;
}
.stApp:has(.lang-marker-my) .lp-hero-title em,
.stApp:has(.lang-marker-my) .ws-title em,
.stApp:has(.lang-marker-my) .brand-ai { font-style: normal; }
.stApp:has(.lang-marker-my) .eyebrow,
.stApp:has(.lang-marker-my) .ws-brand-sub,
.stApp:has(.lang-marker-my) .detected-head,
.stApp:has(.lang-marker-my) .mini-eyebrow,
.stApp:has(.lang-marker-my) .promise-eyebrow,
.stApp:has(.lang-marker-my) .cta-eyebrow {
    letter-spacing: 0.01em !important;
    text-transform: none !important;
}
.stApp:has(.lang-marker-my) .lp-hero-sub,
.stApp:has(.lang-marker-my) .lp-section-sub,
.stApp:has(.lang-marker-my) .feature-card p,
.stApp:has(.lang-marker-my) .how-step p,
.stApp:has(.lang-marker-my) .screens-copy p,
.stApp:has(.lang-marker-my) .promise-list li,
.stApp:has(.lang-marker-my) .card-head p,
.stApp:has(.lang-marker-my) .ws-sub,
.stApp:has(.lang-marker-my) .step-text,
.stApp:has(.lang-marker-my) .faq-item p { line-height: 1.8; }
.stApp:has(.lang-marker-my) .brand { font-size: 1.02rem; }
.stApp:has(.lang-marker-my) .lp-hero-title {
    font-size: clamp(2.15rem, 4.3vw, 3.45rem) !important;
    line-height: 1.42 !important;
}
.stApp:has(.lang-marker-my) .ws-title { line-height: 1.4 !important; }
"""

GLOBAL_CSS = BASE_CSS + APP_CSS + MYANMAR_CSS


def inject_css() -> None:
    """Render the shared stylesheet once per page run."""
    import streamlit as st

    st.markdown(f"<style>{GLOBAL_CSS}</style>", unsafe_allow_html=True)
