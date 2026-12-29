"""Landing page for Smart Kitchen AI (English / Myanmar)."""

import streamlit as st

from i18n import get_lang, landing_text, toggle_lang, tr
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


def _hero_copy(L: dict) -> str:
    return f"""
    <div class="lp-hero-copy">
      <span class="lp-hero-pill"><span class="spark">{ICON_SPARK}</span> {L['hero_pill']}</span>
      <h1 class="lp-hero-title">{L['hero_title']}</h1>
      <p class="lp-hero-sub">{L['hero_sub']}</p>
    </div>
    """


def _hero_meta(L: dict) -> str:
    return f"""
    <div class="lp-hero-meta">
      <span><span class="tick">{ICON_CHECK}</span> {L['hero_meta_try']}</span>
      <span><span class="tick">{ICON_CHECK}</span> {L['hero_meta_account']}</span>
      <span><span class="tick">{ICON_CHECK}</span> {L['hero_meta_devices']}</span>
      <a href="#how">{L['hero_meta_how']} {ICON_ARROW}</a>
    </div>
    """


def _hero_stage(L: dict) -> str:
    chips = "".join(f'<span class="chip">{chip}</span>' for chip in L["stage_chips"])
    list_rows = "".join(
        (
            f'<div class="list-row{" done" if done else ""}">'
            f'<span class="tick">{"✓" if done else ""}</span> {text}</div>'
        )
        for text, done in L["stage_list_items"]
    )
    return _clean(
        f"""
<div class="hero-stage">
  <div class="stage-blob blob-a"></div>
  <div class="stage-blob blob-b"></div>
  <div class="stage-dots"></div>
  <div class="float-card card-scan">
    <div class="mini-eyebrow">{L['stage_scan_eyebrow']}</div>
    <div class="scan-title">{L['stage_scan_title']}</div>
    <div class="chip-row">{chips}</div>
  </div>
  <div class="float-card card-recipe">
    <div class="rc-top">
      <span class="mini-eyebrow">{L['stage_best_match']}</span>
      <span class="match-pill">{L['stage_match_pill']}</span>
    </div>
    <div class="rc-title">{L['stage_recipe_title']}</div>
    <div class="rc-meta"><span>{L['stage_meta_time']}</span><span>{L['stage_meta_kcal']}</span><span>{L['stage_meta_servings']}</span></div>
    <div class="match-bar"><span style="width:92%"></span></div>
    <div class="rc-steps"><span>1</span><span>2</span><span>3</span><em>{L['stage_steps']}</em></div>
  </div>
  <div class="float-card card-list">
    <div class="mini-eyebrow">{L['stage_list_title']}</div>
    {list_rows}
  </div>
  <div class="float-badge"><span class="dot"></span> {L['stage_powered']}</div>
</div>
"""
    )


def _features(L: dict) -> str:
    f1_chips = "".join(f'<span class="chip">{chip}</span>' for chip in L["feature1_chips"])
    f3_rows = "".join(
        (
            f'<div class="fv-row{" on" if done else ""}">'
            f'<span class="l"><i></i> {name}</span><em>{qty}</em></div>'
        )
        for name, qty, done in L["feature3_rows"]
    )
    return f"""
<section id="features" class="lp-section">
  <div class="lp-section-head">
    <span class="eyebrow">{L['features_eyebrow']}</span>
    <h2 class="lp-section-title">{L['features_title']}</h2>
    <p class="lp-section-sub">{L['features_sub']}</p>
  </div>
  <div class="feature-grid">
    <div class="feature-card">
      <div class="feature-icon">{ICON_CAMERA}</div>
      <h3>{L['feature1_title']}</h3>
      <p>{L['feature1_text']}</p>
      <div class="feature-visual">
        <div class="chip-row">{f1_chips}</div>
        <div class="fv-drop">{L['feature1_drop']}</div>
      </div>
    </div>
    <div class="feature-card">
      <div class="feature-icon">{ICON_PAN}</div>
      <h3>{L['feature2_title']}</h3>
      <p>{L['feature2_text']}</p>
      <div class="feature-visual">
        <div class="fv-recipe-top"><span>{L['feature2_visual_title']}</span><span>{L['feature2_visual_match']}</span></div>
        <div class="fv-bar"><span style="width:92%"></span></div>
        <div class="fv-row"><span class="l">{L['feature2_visual_meta']}</span><em>{L['feature2_visual_steps']}</em></div>
      </div>
    </div>
    <div class="feature-card">
      <div class="feature-icon">{ICON_CART}</div>
      <h3>{L['feature3_title']}</h3>
      <p>{L['feature3_text']}</p>
      <div class="feature-visual">
        {f3_rows}
      </div>
    </div>
  </div>
</section>
"""


def _promise_item(text: str) -> str:
    return f'<li><span class="ptick">{ICON_CHECK}</span> {text}</li>'


def _how(L: dict) -> str:
    promise_items = "".join(_promise_item(item) for item in L["promise_items"])
    return f"""
<section id="how" class="lp-section">
  <div class="lp-section-head">
    <span class="eyebrow">{L['how_eyebrow']}</span>
    <h2 class="lp-section-title">{L['how_title']}</h2>
    <p class="lp-section-sub">{L['how_sub']}</p>
  </div>
  <div class="how-grid">
    <div class="steps-panel">
      <div class="how-step">
        <div class="how-num">01</div>
        <div><h4>{L['how1_title']}</h4><p>{L['how1_text']}</p></div>
      </div>
      <div class="how-step">
        <div class="how-num">02</div>
        <div><h4>{L['how2_title']}</h4><p>{L['how2_text']}</p></div>
      </div>
      <div class="how-step">
        <div class="how-num">03</div>
        <div><h4>{L['how3_title']}</h4><p>{L['how3_text']}</p></div>
      </div>
    </div>
    <div class="promise-panel">
      <div>
        <div class="promise-eyebrow">{L['promise_eyebrow']}</div>
        <h3>{L['promise_title']}</h3>
        <ul class="promise-list">
          {promise_items}
        </ul>
      </div>
      <div class="promise-foot">{L['promise_foot']}</div>
    </div>
  </div>
</section>
"""


def _point(icon: str, text: str) -> str:
    return f'<li><span class="sp-ic">{icon}</span> {text}</li>'


def _screens(L: dict) -> str:
    points = "".join(_point(icon, text) for icon, text in zip(
        (ICON_PHONE, ICON_MONITOR, ICON_SPARK, ICON_SHIELD), L["screens_points"]
    ))
    return f"""
<section id="screens" class="lp-section">
  <div class="screens-grid">
    <div class="screens-copy">
      <span class="eyebrow">{L['screens_eyebrow']}</span>
      <h2>{L['screens_title']}</h2>
      <p>{L['screens_text']}</p>
      <ul class="screen-points">
        {points}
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
          <div class="p-tabs"><span class="on">{L['mock_scan']}</span><span>{L['mock_recipes']}</span><span>{L['mock_shopping']}</span></div>
          <div class="p-card">
            <div class="b-line accent w40"></div>
            <div class="b-line w70"></div>
            <div class="b-line w50"></div>
            <div class="p-btn">{L['mock_analyze']}</div>
          </div>
          <div class="p-stat"><span>{L['mock_menus']}</span><span>410 kcal</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
"""


def _faq_html(L: dict) -> str:
    rows = []
    for q, a in L["faq_items"]:
        rows.append(
            f'<details class="faq-item"><summary>{q}<span class="faq-plus">+</span></summary><p>{a}</p></details>'
        )
    return _clean(
        '<section id="faq" class="lp-section">'
        '<div class="lp-section-head">'
        f'<span class="eyebrow">{L["faq_eyebrow"]}</span>'
        f'<h2 class="lp-section-title">{L["faq_title"]}</h2>'
        "</div>"
        f'<div class="faq-wrap">{"".join(rows)}</div>'
        "</section>"
    )


def _cta_copy(L: dict) -> str:
    return f"""
    <div class="cta-eyebrow">{L['cta_eyebrow']}</div>
    <h2 class="cta-title">{L['cta_title']}</h2>
    <p class="cta-sub">{L['cta_sub']}</p>
    """


def _footer(L: dict) -> str:
    return f"""
    <footer class="lp-footer">
      <div class="lp-footer-left">
        {_brand()}
        <div class="lp-footer-note">{L['footer_note']}</div>
      </div>
      <div class="lp-footer-links">
        <a href="#features">{L['nav_features']}</a>
        <a href="#how">{L['nav_how']}</a>
        <a href="#screens">{L['nav_screens']}</a>
        <a href="#faq">{L['nav_faq']}</a>
      </div>
    </footer>
    """


def _nav(L: dict) -> str:
    return f"""
    <nav class="lp-nav">
      <a class="brand" href="#top">{_brand()}</a>
      <div class="lp-links">
        <a href="#features">{L['nav_features']}</a>
        <a href="#how">{L['nav_how']}</a>
        <a href="#screens">{L['nav_screens']}</a>
        <a href="#faq">{L['nav_faq']}</a>
      </div>
    </nav>
    """


def render_landing(on_enter) -> None:
    """Render the full marketing landing page in the active language."""
    lang = get_lang()
    L = landing_text(lang)
    T = tr  # app-level labels (language toggle etc.)

    st.markdown('<div id="top"></div>', unsafe_allow_html=True)

    with st.container(key="lp_nav"):
        nav_col, lang_col, btn_col = st.columns([1, 0.17, 0.32], vertical_alignment="center", wrap=False)
        with nav_col:
            st.markdown(_clean(_nav(L)), unsafe_allow_html=True)
        with lang_col:
            st.button(
                T("lang_toggle"),
                icon=":material/translate:",
                key="landing_lang_toggle",
                on_click=toggle_lang,
                help=T("lang_toggle_help"),
                width="stretch",
            )
        with btn_col:
            st.button(
                L["open_app"],
                icon=":material/arrow_forward:",
                key="nav_open_app",
                on_click=on_enter,
                width="content",
            )

    # Brand + links row is rendered together to keep the nav on one line.
    with st.container(key="hero_cols"):
        left, right = st.columns([1.06, 0.94], wrap=False)
        with left:
            st.markdown(_clean(_hero_copy(L)), unsafe_allow_html=True)
            with st.container(key="hero_cta"):
                st.button(
                    L["cta_button"],
                    icon=":material/restaurant_menu:",
                    type="primary",
                    key="hero_open_app",
                    on_click=on_enter,
                    width="stretch",
                )
            st.markdown(_clean(_hero_meta(L)), unsafe_allow_html=True)
        with right:
            st.markdown(_hero_stage(L), unsafe_allow_html=True)

    st.markdown(_clean(_features(L)), unsafe_allow_html=True)
    st.markdown(_clean(_how(L)), unsafe_allow_html=True)
    st.markdown(_clean(_screens(L)), unsafe_allow_html=True)
    st.markdown(_faq_html(L), unsafe_allow_html=True)

    with st.container(key="lp_cta"):
        st.markdown(_clean(_cta_copy(L)), unsafe_allow_html=True)
        st.button(
            L["cta_button"],
            icon=":material/arrow_forward:",
            key="bottom_open_app",
            on_click=on_enter,
            width="stretch",
        )

    st.markdown(_clean(_footer(L)), unsafe_allow_html=True)
