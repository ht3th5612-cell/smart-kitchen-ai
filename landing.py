"""Landing page for Smart Kitchen AI."""

import streamlit as st

from theme import (
    ICON_ARROW,
    ICON_CAMERA,
    ICON_CART,
    ICON_CHECK,
    ICON_CLOCK,
    ICON_LEAF,
    ICON_MONITOR,
    ICON_PAN,
    ICON_PHONE,
    ICON_SHIELD,
    ICON_SPARK,
    LOGO_SVG,
)


def _clean(markup: str) -> str:
    """Normalize HTML so Streamlit markdown never treats it as indented code."""
    return "\n".join(line.strip() for line in markup.strip().splitlines())


def _brand(extra_class: str = "") -> str:
    return (
        f'<span class="brand {extra_class}">'
        f'<span class="brand-mark">{LOGO_SVG}</span>'
        f'<span>Smart Kitchen <span class="brand-ai">AI</span></span>'
        f"</span>"
    )


HERO_COPY = f"""
<div class="lp-hero-copy">
  <span class="lp-hero-pill"><span class="spark">{ICON_SPARK}</span> Your AI sous-chef for everyday cooking</span>
  <h1 class="lp-hero-title">Cook something <em>delicious</em> with what you <span class="underline">already have.</span></h1>
  <p class="lp-hero-sub">Snap a photo of your fridge or type the ingredients on hand — Smart Kitchen AI finds recipes you can cook right now, then builds your shopping list.</p>
</div>
"""

HERO_META = f"""
<div class="lp-hero-meta">
  <span><span class="tick">{ICON_CHECK}</span> Free to try</span>
  <span><span class="tick">{ICON_CHECK}</span> No account needed</span>
  <span><span class="tick">{ICON_CHECK}</span> Phone &amp; desktop</span>
  <a href="#how">See how it works {ICON_ARROW}</a>
</div>
"""


def _hero_stage() -> str:
    return _clean(
        """
<div class="hero-stage">
  <div class="stage-blob blob-a"></div>
  <div class="stage-blob blob-b"></div>
  <div class="stage-dots"></div>
  <div class="float-card card-scan">
    <div class="mini-eyebrow">Fridge scan</div>
    <div class="scan-title">6 ingredients found</div>
    <div class="chip-row">
      <span class="chip">🥚 Eggs</span>
      <span class="chip">🍅 Tomatoes</span>
      <span class="chip">🧅 Onion</span>
      <span class="chip">🧀 Feta</span>
      <span class="chip">🥬 Spinach</span>
    </div>
  </div>
  <div class="float-card card-recipe">
    <div class="rc-top">
      <span class="mini-eyebrow">Best match</span>
      <span class="match-pill">92% match</span>
    </div>
    <div class="rc-title">Tomato &amp; spinach frittata</div>
    <div class="rc-meta"><span>⏱ 20 min</span><span>🔥 380 kcal</span><span>🍽 2 servings</span></div>
    <div class="match-bar"><span style="width:92%"></span></div>
    <div class="rc-steps"><span>1</span><span>2</span><span>3</span><em>3 easy steps</em></div>
  </div>
  <div class="float-card card-list">
    <div class="mini-eyebrow">Shopping list</div>
    <div class="list-row done"><span class="tick">✓</span> Eggs</div>
    <div class="list-row done"><span class="tick">✓</span> Tomatoes</div>
    <div class="list-row"><span class="tick"></span> Fresh spinach</div>
    <div class="list-row"><span class="tick"></span> Feta cheese</div>
  </div>
  <div class="float-badge"><span class="dot"></span> Powered by Gemini</div>
</div>
"""
    )


HERO_STAGE = _hero_stage()


FEATURES = f"""
<section id="features" class="lp-section">
  <div class="lp-section-head">
    <span class="eyebrow">What it does</span>
    <h2 class="lp-section-title">One kitchen assistant, three superpowers.</h2>
    <p class="lp-section-sub">Everything you need to turn random fridge contents into a real meal — without endless scrolling or another grocery run.</p>
  </div>
  <div class="feature-grid">
    <div class="feature-card">
      <div class="feature-icon">{ICON_CAMERA}</div>
      <h3>Snap your fridge</h3>
      <p>Upload a photo of your fridge or pantry and we&rsquo;ll spot the ingredients you already have — no typing required.</p>
      <div class="feature-visual">
        <div class="chip-row">
          <span class="chip">🥚 Eggs</span>
          <span class="chip">🍅 Tomatoes</span>
          <span class="chip">🥬 Spinach</span>
        </div>
        <div class="fv-drop">📷 Drop a fridge photo here</div>
      </div>
    </div>
    <div class="feature-card">
      <div class="feature-icon">{ICON_PAN}</div>
      <h3>Find recipes that fit</h3>
      <p>Type what&rsquo;s on hand or let the photo do the talking. Get three cookable menus ranked by how well they match your kitchen.</p>
      <div class="feature-visual">
        <div class="fv-recipe-top"><span>🍳 Tomato &amp; spinach frittata</span><span>92% match</span></div>
        <div class="fv-bar"><span style="width:92%"></span></div>
        <div class="fv-row"><span class="l">⏱ 20 min &nbsp;·&nbsp; 🔥 380 kcal</span><em>3 easy steps</em></div>
      </div>
    </div>
    <div class="feature-card">
      <div class="feature-icon">{ICON_CART}</div>
      <h3>Build a shopping list</h3>
      <p>Pick any dish and get a tidy checklist of ingredients with quantities, plus clear cooking steps. Copy it to your notes or download it.</p>
      <div class="feature-visual">
        <div class="fv-row on"><span class="l"><i></i> Eggs</span><em>4</em></div>
        <div class="fv-row on"><span class="l"><i></i> Tomatoes</span><em>3</em></div>
        <div class="fv-row"><span class="l"><i></i> Fresh spinach</span><em>1 bag</em></div>
        <div class="fv-row"><span class="l"><i></i> Feta cheese</span><em>100 g</em></div>
      </div>
    </div>
  </div>
</section>
"""


def _promise_item(text: str) -> str:
    return f'<li><span class="ptick">{ICON_CHECK}</span> {text}</li>'


HOW = f"""
<section id="how" class="lp-section">
  <div class="lp-section-head">
    <span class="eyebrow">How it works</span>
    <h2 class="lp-section-title">From fridge to dinner in three easy steps.</h2>
    <p class="lp-section-sub">No setup, no complicated filters. Just tell Smart Kitchen what you have and let it do the thinking.</p>
  </div>
  <div class="how-grid">
    <div class="steps-panel">
      <div class="how-step">
        <div class="how-num">01</div>
        <div><h4>Snap it or type it</h4><p>Photograph your fridge or pantry, or simply type the ingredients you have on hand.</p></div>
      </div>
      <div class="how-step">
        <div class="how-num">02</div>
        <div><h4>Pick your best match</h4><p>Get three cookable recipes ranked by how well they match what&rsquo;s already in your kitchen.</p></div>
      </div>
      <div class="how-step">
        <div class="how-num">03</div>
        <div><h4>Shop and start cooking</h4><p>Turn any dish into a tidy ingredient checklist with quantities, then tick items off as you go.</p></div>
      </div>
    </div>
    <div class="promise-panel">
      <div>
        <div class="promise-eyebrow">Why you&rsquo;ll love it</div>
        <h3>Less food wasted.<br>Less guesswork at 6 p.m.</h3>
        <ul class="promise-list">
          {_promise_item("Recipes built around what you already own")}
          {_promise_item("Missing ingredients clearly flagged before you start")}
          {_promise_item("A shopping list you can tick off in the store")}
          {_promise_item("One experience that feels right on phone and desktop")}
        </ul>
      </div>
      <div class="promise-foot">Powered by Google Gemini &nbsp;·&nbsp; Works in any modern browser</div>
    </div>
  </div>
</section>
"""


def _point(icon: str, text: str) -> str:
    return f'<li><span class="sp-ic">{icon}</span> {text}</li>'


SCREENS = f"""
<section id="screens" class="lp-section">
  <div class="screens-grid">
    <div class="screens-copy">
      <span class="eyebrow">Phone + desktop</span>
      <h2>Beautiful on the big screen. Effortless on the small one.</h2>
      <p>The same smart kitchen, tuned for wherever you are cooking. On phones, the workspace becomes a thumb-friendly switcher with full-width buttons and neatly stacked cards. On desktop, everything breathes with a spacious, focused layout.</p>
      <ul class="screen-points">
        {_point(ICON_PHONE, "Thumb-friendly tabs &amp; buttons")}
        {_point(ICON_MONITOR, "Cards that stack on any screen")}
        {_point(ICON_SPARK, "Copy your list for notes apps")}
        {_point(ICON_SHIELD, "Installable Android app")}
      </ul>
    </div>
    <div class="devices">
      <div class="browser-mock">
        <div class="browser-bar">
          <span class="bdot"></span><span class="bdot"></span><span class="bdot"></span>
          <span class="burl">smart-kitchen-ai.streamlit.app</span>
        </div>
        <div class="browser-body">
          <div class="b-line accent w30"></div>
          <div class="b-line big w70"></div>
          <div class="b-line w50"></div>
          <div class="b-cols">
            <div class="b-card">
              <span class="b-chip"></span><span class="b-chip warm"></span><span class="b-chip"></span>
              <div class="b-line w80" style="margin-top:.5rem"></div>
              <div class="b-line w55"></div>
              <div class="b-line w70"></div>
            </div>
            <div class="b-card">
              <div class="b-line accent w40"></div>
              <div class="b-line big w80"></div>
              <div class="b-line w55"></div>
              <div class="b-line w70"></div>
              <div class="b-line w40"></div>
            </div>
          </div>
        </div>
      </div>
      <div class="phone-mock">
        <div class="phone-screen">
          <div class="phone-notch"></div>
          <div class="p-nav"><i></i> Smart Kitchen AI</div>
          <div class="b-line big w80"></div>
          <div class="b-line w55"></div>
          <div class="p-tabs"><span class="on">Scan</span><span>Recipes</span><span>Shopping</span></div>
          <div class="p-card">
            <div class="b-line accent w40"></div>
            <div class="b-line w70"></div>
            <div class="b-line w50"></div>
            <div class="p-btn">Analyze photo</div>
          </div>
          <div class="p-stat"><span>3 menus</span><span>410 kcal</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
"""


FAQ_ITEMS = [
    (
        "Do I need an account to use it?",
        "No. Open the app and you&rsquo;re cooking. There&rsquo;s nothing to sign up for and nothing to download — though an Android APK is available if you prefer an app icon on your home screen.",
    ),
    (
        "Do I need my own Gemini API key?",
        "The hosted version uses the site&rsquo;s own Gemini connection. If you run Smart Kitchen AI yourself, add your Gemini API key to <code>.env</code> or Streamlit Secrets, or paste it under Settings in the app.",
    ),
    (
        "How accurate are the recipes and calorie estimates?",
        "Recipes and calorie estimates are AI-generated suggestions meant to inspire you. Always double-check allergens, raw-meat and seafood safety, and any dietary restrictions before cooking.",
    ),
    (
        "Can I use it on my phone?",
        "Yes. Use the web app in any phone browser or install the Smart Kitchen AI Android app. The layout switches to full-width buttons, scrollable tabs and stacked cards so everything is easy to tap.",
    ),
    (
        "Where can I get a free Gemini API key?",
        'Visit <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">Google AI Studio</a>, create a key, and paste it into Settings if the app asks for one.',
    ),
]


def _faq_html() -> str:
    rows = []
    for q, a in FAQ_ITEMS:
        rows.append(
            f'<details class="faq-item"><summary>{q}<span class="faq-plus">+</span></summary><p>{a}</p></details>'
        )
    return _clean(
        '<section id="faq" class="lp-section">'
        '<div class="lp-section-head">'
        '<span class="eyebrow">Good to know</span>'
        '<h2 class="lp-section-title">Questions, answered.</h2>'
        "</div>"
        f'<div class="faq-wrap">{"".join(rows)}</div>'
        "</section>"
    )


FAQ = _faq_html()

CTA_COPY = """
<div class="cta-eyebrow">Ready when you are</div>
<h2 class="cta-title">Hungry? Let&rsquo;s see what you can make.</h2>
<p class="cta-sub">Open the kitchen, show us what&rsquo;s in the fridge, and get dinner ideas in seconds.</p>
"""

FOOTER = f"""
<footer class="lp-footer">
  <div class="lp-footer-left">
    {_brand()}
    <div class="lp-footer-note">AI recipe suggestions can be imperfect — always check allergens, freshness and food safety before cooking.</div>
  </div>
  <div class="lp-footer-links">
    <a href="#features">Features</a>
    <a href="#how">How it works</a>
    <a href="#screens">Phone &amp; desktop</a>
    <a href="#faq">FAQ</a>
  </div>
</footer>
"""


NAV = f"""
<nav class="lp-nav">
  <a class="brand" href="#top">{_brand()}</a>
  <div class="lp-links">
    <a href="#features">Features</a>
    <a href="#how">How it works</a>
    <a href="#screens">Phone &amp; desktop</a>
    <a href="#faq">FAQ</a>
  </div>
</nav>
"""


def render_landing(on_enter) -> None:
    """Render the full marketing landing page."""
    st.markdown('<div id="top"></div>', unsafe_allow_html=True)

    with st.container(key="lp_nav"):
        nav_col, btn_col = st.columns([1, 0.34], vertical_alignment="center", wrap=False)
        with nav_col:
            st.markdown(_clean(NAV), unsafe_allow_html=True)
        with btn_col:
            st.button(
                "Open app",
                icon=":material/arrow_forward:",
                key="nav_open_app",
                on_click=on_enter,
                width="content",
            )

    # Brand + links row is rendered together to keep the nav on one line.
    with st.container(key="hero_cols"):
        left, right = st.columns([1.06, 0.94], wrap=False)
        with left:
            st.markdown(_clean(HERO_COPY), unsafe_allow_html=True)
            with st.container(key="hero_cta"):
                st.button(
                    "Open the kitchen",
                    icon=":material/restaurant_menu:",
                    type="primary",
                    key="hero_open_app",
                    on_click=on_enter,
                    width="stretch",
                )
            st.markdown(_clean(HERO_META), unsafe_allow_html=True)
        with right:
            st.markdown(HERO_STAGE, unsafe_allow_html=True)

    st.markdown(_clean(FEATURES), unsafe_allow_html=True)
    st.markdown(_clean(HOW), unsafe_allow_html=True)
    st.markdown(_clean(SCREENS), unsafe_allow_html=True)
    st.markdown(FAQ, unsafe_allow_html=True)

    with st.container(key="lp_cta"):
        st.markdown(_clean(CTA_COPY), unsafe_allow_html=True)
        st.button(
            "Open the kitchen",
            icon=":material/arrow_forward:",
            key="bottom_open_app",
            on_click=on_enter,
            width="stretch",
        )

    st.markdown(_clean(FOOTER), unsafe_allow_html=True)
