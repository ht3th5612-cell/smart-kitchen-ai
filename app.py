import html
import json
import os
import re

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image, ImageOps

from landing import render_landing
from theme import (
    GLOBAL_CSS,
    ICON_CAMERA,
    ICON_CART,
    ICON_CHECK,
    ICON_CLOCK,
    ICON_PAN,
    ICON_SHIELD,
    ICON_SPARK,
    LOGO_SVG,
)

load_dotenv()

st.set_page_config(
    page_title="Smart Kitchen AI",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="collapsed",
)
st.markdown(f"<style>{GLOBAL_CSS}</style>", unsafe_allow_html=True)

MODEL_ID = (os.getenv("GEMINI_MODEL") or "gemini-3.5-flash-lite").strip()
CLEAR_KEYS = [
    "photo_result",
    "photo_sig",
    "photo_run_id",
    "photo_upload",
    "text_result",
    "text_result_source",
    "text_input_count",
    "text_run_id",
    "menu_result",
    "menu_name_fallback",
    "menu_run_id",
]

if "view" not in st.session_state:
    st.session_state["view"] = "landing"


def enter_app() -> None:
    st.session_state["view"] = "app"


def go_home() -> None:
    st.session_state["view"] = "landing"


def reset_workspace() -> None:
    for key in CLEAR_KEYS:
        st.session_state.pop(key, None)


def get_api_key() -> str:
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if key:
        return key
    try:
        if "GEMINI_API_KEY" in st.secrets:
            secret = str(st.secrets["GEMINI_API_KEY"]).strip()
            if secret:
                return secret
    except Exception:
        pass
    return str(st.session_state.get("user_api_key", "")).strip()


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def to_number(value, default: float = 0.0) -> float:
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        match = re.search(r"[-+]?\d*\.?\d+", value)
        if match:
            return float(match.group(0))
    return default


def parse_json_response(text: str) -> dict:
    cleaned = (text or "").strip()
    if not cleaned:
        raise ValueError("The model returned an empty response.")
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```[a-zA-Z0-9_-]*\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned).strip()
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start == -1 or end <= start:
            raise
        data = json.loads(cleaned[start : end + 1])
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object from the model.")
    return data


INGREDIENT_ICONS = [
    ("egg", "🥚"), ("tomato", "🍅"), ("onion", "🧅"), ("garlic", "🧄"),
    ("chicken", "🍗"), ("beef", "🥩"), ("steak", "🥩"), ("pork", "🥓"),
    ("fish", "🐟"), ("salmon", "🐟"), ("shrimp", "🍤"), ("prawn", "🍤"),
    ("milk", "🥛"), ("cheese", "🧀"), ("feta", "🧀"), ("butter", "🧈"),
    ("bread", "🍞"), ("rice", "🍚"), ("pasta", "🍝"), ("noodle", "🍜"),
    ("potato", "🥔"), ("carrot", "🥕"), ("spinach", "🥬"), ("lettuce", "🥬"),
    ("pepper", "🫑"), ("mushroom", "🍄"), ("lemon", "🍋"), ("lime", "🍈"),
    ("avocado", "🥑"), ("corn", "🌽"), ("broccoli", "🥦"), ("cucumber", "🥒"),
    ("yogurt", "🥣"), ("oil", "🫒"), ("salt", "🧂"), ("flour", "🌾"),
    ("bean", "🫘"), ("tofu", "🧊"), ("chili", "🌶️"), ("herb", "🌿"),
    ("banana", "🍌"), ("apple", "🍎"), ("berry", "🍓"), ("honey", "🍯"),
]


def ingredient_icon(name: str) -> str:
    lowered = str(name).lower()
    for keyword, emoji in INGREDIENT_ICONS:
        if keyword in lowered:
            return emoji
    return "🥄"


def panel_head(icon: str, tone: str, title: str, text: str) -> str:
    return (
        f'<div class="card-head"><div class="ch-icon {tone}">{icon}</div>'
        f'<div><h3>{title}</h3><p>{text}</p></div></div>'
    )


def steps_html(steps) -> str:
    if not isinstance(steps, list):
        steps = [steps]
    items = []
    for idx, step in enumerate(steps, start=1):
        text = str(step).strip()
        if not text:
            continue
        items.append(
            f'<li><span class="step-n">{idx}</span><span class="step-text">{esc(text)}</span></li>'
        )
    return f'<ol class="step-list">{"".join(items)}</ol>' if items else ""


def detected_card(detected) -> str:
    if not isinstance(detected, list):
        detected = [detected]
    chips = []
    for item in detected:
        label = str(item).strip()
        if label:
            chips.append(f'<span class="chip">{ingredient_icon(label)} {esc(label)}</span>')
    if not chips:
        return ""
    return (
        '<div class="detected-card"><div class="detected-head">Detected ingredients'
        f'<span class="count-pill">{len(chips)}</span></div>'
        f'<div class="chip-row">{"".join(chips)}</div></div>'
    )


def stat_tiles(recipes: list[dict], input_count: int) -> str:
    cal_values = [to_number(r.get("estimated_calories"), -1) for r in recipes if isinstance(r, dict)]
    valid_cals = [v for v in cal_values if v >= 0]
    avg_cal = round(sum(valid_cals) / len(valid_cals)) if valid_cals else None
    avg_html = f"{avg_cal}<small>kcal</small>" if avg_cal is not None else "—"
    return (
        '<div class="stat-grid">'
        f'<div class="stat-tile"><div class="stat-value">{len(recipes)}</div><div class="stat-label">Menus found</div></div>'
        f'<div class="stat-tile"><div class="stat-value">{avg_html}</div><div class="stat-label">Avg calories</div></div>'
        f'<div class="stat-tile"><div class="stat-value">{input_count}</div><div class="stat-label">Input items</div></div>'
        "</div>"
    )


def render_recipe_cards(recipes: list, missing_key: str, run_id: str, show_raw_json: bool = False):
    if not isinstance(recipes, list):
        recipes = []
    recipes = [r for r in recipes if isinstance(r, dict)]
    if not recipes:
        st.info("No recipes were returned. Try adding a few more ingredients and try again.")
        return

    for idx, recipe in enumerate(recipes, start=1):
        name = esc(recipe.get("name", f"Recipe {idx}"))
        calories = esc(recipe.get("estimated_calories", "N/A"))
        match_pct = recipe.get("match_percentage")
        cook_time = recipe.get("cook_time_mins")
        missing = recipe.get(missing_key) or []
        if not isinstance(missing, list):
            missing = [missing]
        steps = recipe.get("steps") or []

        pills = f'<span class="pill pill-warm">🔥 {calories} kcal</span>'
        if match_pct is not None:
            pills += f'<span class="pill">🎯 {esc(match_pct)}% match</span>'
        if cook_time is not None:
            pills += f'<span class="pill pill-gold">⏱ {esc(cook_time)} min</span>'

        with st.container(key=f"rcard_{run_id}_{idx}"):
            st.markdown(
                f'<div class="recipe-top"><div class="recipe-index">{idx:02d}</div>'
                f'<div><h3 class="recipe-title">{name}</h3><div class="pill-row">{pills}</div></div></div>',
                unsafe_allow_html=True,
            )
            left, right = st.columns([0.82, 1.5], gap="large", wrap=False)
            with left:
                with st.container(key=f"needbox_{run_id}_{idx}"):
                    label = "Ingredients to add" if missing_key == "missing_ingredients" else "Extra items needed"
                    st.markdown(f'<div class="mini-label">{label}</div>', unsafe_allow_html=True)
                    if missing:
                        for item_idx, item in enumerate(missing):
                            st.checkbox(str(item), key=f"{run_id}_{missing_key}_{idx}_{item_idx}")
                    else:
                        st.markdown(
                            f'<div class="need-empty">{ICON_CHECK} You already have everything you need</div>',
                            unsafe_allow_html=True,
                        )
            with right:
                st.markdown('<div class="mini-label">How to make it</div>', unsafe_allow_html=True)
                html_steps = steps_html(steps)
                if html_steps:
                    st.markdown(html_steps, unsafe_allow_html=True)
                else:
                    st.caption("No cooking steps were returned for this recipe.")


def render_photo_tab(show_raw_json: bool):
    with st.container(key="scan_input"):
        st.markdown(
            panel_head(
                ICON_CAMERA,
                "",
                "Snap your fridge",
                "Upload a clear photo of your fridge, pantry or counter and we&rsquo;ll identify the ingredients inside.",
            ),
            unsafe_allow_html=True,
        )
        uploaded = st.file_uploader(
            "Fridge or ingredient photo",
            type=["jpg", "jpeg", "png", "webp"],
            key="photo_upload",
            label_visibility="collapsed",
            max_upload_size=10,
        )
        if not uploaded:
            st.markdown(
                '<div class="tips-grid">'
                f'<div class="tip"><span class="tip-ic">{ICON_CAMERA}</span><span><b>Bright &amp; clear</b>Open the door fully</span></div>'
                f'<div class="tip"><span class="tip-ic">{ICON_CLOCK}</span><span><b>Take your time</b>Avoid blurry shots</span></div>'
                f'<div class="tip"><span class="tip-ic">{ICON_CHECK}</span><span><b>Show the shelves</b>One or all of them</span></div>'
                "</div>",
                unsafe_allow_html=True,
            )

    if not uploaded:
        return

    try:
        image = ImageOps.exif_transpose(Image.open(uploaded)).convert("RGB")
    except Exception:
        st.error("Could not read that image. Please upload a JPG, PNG, or WebP photo.")
        return

    file_sig = f"{uploaded.name}:{uploaded.size}:{getattr(uploaded, 'file_id', '')}"
    st.markdown(
        '<div class="section-mini"><h3>Ready to scan</h3><span>Review your photo, then analyze</span></div>',
        unsafe_allow_html=True,
    )
    with st.container(key="scan_preview"):
        img_col, act_col = st.columns([0.9, 1.1], gap="large", vertical_alignment="center", wrap=False)
        with img_col:
            st.image(image, width="stretch")
        with act_col:
            st.markdown(
                '<div class="mini-label">Fridge photo</div>'
                '<p style="color:var(--muted);font-size:.95rem;line-height:1.65;margin:0 0 1rem;">'
                "We&rsquo;ll detect the visible ingredients and suggest recipes you can cook with what you have. "
                "Nothing is stored after your session ends.</p>",
                unsafe_allow_html=True,
            )
            analyze = st.button(
                "Analyze photo",
                type="primary",
                icon=":material/auto_awesome:",
                key="btn_photo",
                width="stretch",
            )

    if analyze:
        prompt = (
            "Analyze this fridge image. Return JSON with keys: "
            "detected_ingredients (list of strings), "
            "recipes (list of objects with name, cook_time_mins, estimated_calories, "
            "missing_ingredients, steps)."
        )
        with st.spinner("Reading your fridge..."):
            data = call_gemini_json([prompt, image])
        if data:
            st.session_state["photo_result"] = data
            st.session_state["photo_sig"] = file_sig
            st.session_state["photo_run_id"] = st.session_state.get("photo_run_id", 0) + 1

    if "photo_result" in st.session_state and st.session_state.get("photo_sig") == file_sig:
        data = st.session_state["photo_result"]
        detected_html = detected_card(data.get("detected_ingredients") or [])
        st.markdown(
            '<div class="results-head"><span class="eyebrow">Scan complete</span>'
            '<h2 class="results-title">Here&rsquo;s what we found</h2></div>' + detected_html,
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="section-mini"><h3>Recipes you can make</h3><span>Based on your scan</span></div>',
            unsafe_allow_html=True,
        )
        render_recipe_cards(
            data.get("recipes", []),
            "missing_ingredients",
            f"photo_{st.session_state.get('photo_run_id', 0)}",
        )
        if show_raw_json:
            with st.expander("Raw JSON response"):
                st.json(data)


def render_recipes_tab(show_raw_json: bool, servings: int):
    with st.container(key="finder_input"):
        st.markdown(
            panel_head(
                ICON_PAN,
                "warm",
                "What&rsquo;s in your kitchen?",
                f"List the ingredients you have on hand and we&rsquo;ll suggest three cookable menus for {servings} servings, flagging anything you&rsquo;re missing.",
            ),
            unsafe_allow_html=True,
        )
        ingredients_text = st.text_area(
            "Available ingredients",
            placeholder="e.g. eggs, tomatoes, onion, spinach, feta",
            height=110,
            label_visibility="collapsed",
            key="ingredients_input",
        )
        discover = st.button(
            "Find recipes",
            type="primary",
            icon=":material/restaurant_menu:",
            key="btn_text",
            width="stretch",
        )

    if discover:
        if not ingredients_text.strip():
            st.warning("Please enter at least one ingredient.")
        else:
            prompt = (
                f"Given available ingredients: {ingredients_text}. "
                f"Suggest 3 cookable menus for {servings} servings. Return JSON with key recipes "
                "(list of objects with name, match_percentage, estimated_calories, "
                "extra_ingredients_needed, steps)."
            )
            with st.spinner("Finding recipes that fit..."):
                data = call_gemini_json(prompt)
            if data:
                st.session_state["text_result"] = data
                st.session_state["text_result_source"] = ingredients_text.strip()
                st.session_state["text_input_count"] = len(
                    [x for x in ingredients_text.split(",") if x.strip()]
                )
                st.session_state["text_run_id"] = st.session_state.get("text_run_id", 0) + 1

    if "text_result" in st.session_state:
        data = st.session_state["text_result"]
        recipes = data.get("recipes", [])
        if not isinstance(recipes, list):
            recipes = []
        recipes = [r for r in recipes if isinstance(r, dict)]
        st.markdown(
            '<div class="results-head"><span class="eyebrow">Menu ideas</span>'
            '<h2 class="results-title">Ways to use what you have</h2></div>',
            unsafe_allow_html=True,
        )
        st.markdown(stat_tiles(recipes, st.session_state.get("text_input_count", 0)), unsafe_allow_html=True)
        source = st.session_state.get("text_result_source")
        if source:
            st.markdown(
                f'<div class="source-line">🧺 Based on: <strong>{esc(source)}</strong></div>',
                unsafe_allow_html=True,
            )
        render_recipe_cards(
            recipes,
            "extra_ingredients_needed",
            f"text_{st.session_state.get('text_run_id', 0)}",
        )
        if show_raw_json:
            with st.expander("Raw JSON response"):
                st.json(data)


def render_shopping_tab(show_raw_json: bool, servings: int):
    with st.container(key="shopping_input"):
        st.markdown(
            panel_head(
                ICON_CART,
                "gold",
                "Plan a dish",
                f"Name any dish and we&rsquo;ll build a shopping list with quantities and clear cooking steps for {servings} servings.",
            ),
            unsafe_allow_html=True,
        )
        dish_name = st.text_input(
            "Dish name",
            placeholder="e.g. Chicken curry, vegetable stir-fry, pancakes",
            label_visibility="collapsed",
            key="dish_name",
        )
        create = st.button(
            "Create shopping list",
            type="primary",
            icon=":material/shopping_basket:",
            key="btn_menu",
            width="stretch",
        )

    if create:
        if not dish_name.strip():
            st.warning("Please enter a dish name.")
        else:
            prompt = (
                f"For the dish '{dish_name}' ({servings} servings), return JSON with keys: "
                "menu_name, servings, estimated_calories_per_serving, "
                "ingredients (list of {item, quantity}), steps (list of strings)."
            )
            with st.spinner("Building your shopping list..."):
                data = call_gemini_json(prompt)
            if data:
                st.session_state["menu_result"] = data
                st.session_state["menu_name_fallback"] = dish_name.strip()
                st.session_state["menu_run_id"] = st.session_state.get("menu_run_id", 0) + 1

    if "menu_result" not in st.session_state:
        return

    data = st.session_state["menu_result"]
    fallback_name = st.session_state.get("menu_name_fallback", "Recipe")
    run_id = st.session_state.get("menu_run_id", 0)
    display_name = data.get("menu_name") or fallback_name
    ingredients = data.get("ingredients") or []
    if not isinstance(ingredients, list):
        ingredients = []
    steps = data.get("steps") or []

    with st.container(key="menu_result_card"):
        result_servings = esc(data.get("servings", servings))
        calories = esc(data.get("estimated_calories_per_serving", "N/A"))
        st.markdown(
            '<span class="eyebrow">Shopping list &amp; recipe</span>'
            f'<h2 class="menu-title">{esc(display_name)}</h2>'
            f'<div class="menu-meta"><span class="pill">🍽 {result_servings} servings</span>'
            f'<span class="pill pill-warm">🔥 ~{calories} kcal / serving</span></div>',
            unsafe_allow_html=True,
        )
        st.markdown('<div class="mini-label">Ingredients</div>', unsafe_allow_html=True)

        lines = []
        if ingredients:
            with st.container(key="shop_items"):
                for i, ing in enumerate(ingredients):
                    if not isinstance(ing, dict):
                        ing = {"item": str(ing), "quantity": ""}
                    item = str(ing.get("item", "")).strip()
                    qty = str(ing.get("quantity", "")).strip()
                    label = f"{item} — {qty}".strip(" —")
                    if not label:
                        continue
                    st.checkbox(label, key=f"shop_{run_id}_{i}")
                    lines.append(f"- [ ] {label}")
        else:
            st.caption("No ingredients were returned for this dish.")

        if lines:
            safe_filename = re.sub(r"[^a-z0-9]+", "_", str(fallback_name).lower()).strip("_") or "shopping"
            st.download_button(
                "Download shopping list",
                data="\n".join(lines),
                file_name=f"{safe_filename}_shopping_list.md",
                mime="text/markdown",
                icon=":material/download:",
                width="stretch",
            )
            with st.expander("Copy list as text (great for phones)"):
                st.caption("Use the copy button on the list below, then paste into your notes app.")
                st.code("\n".join(lines), language=None)

        html_steps = steps_html(steps)
        if html_steps:
            st.markdown('<hr class="card-divider"><div class="mini-label">How to cook it</div>', unsafe_allow_html=True)
            st.markdown(html_steps, unsafe_allow_html=True)

        if show_raw_json:
            with st.expander("Raw JSON response"):
                st.json(data)


def call_gemini_json(contents) -> dict | None:
    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=contents,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        return parse_json_response(response.text)
    except Exception as exc:
        message = str(exc)
        if "location is not supported" in message.lower():
            st.error(
                "Gemini API is not available from this network location. "
                "Use the deployed Streamlit app or a supported region."
            )
        else:
            st.error(f"Could not generate a structured response: {message}")
        return None


# ---------------------------------------------------------------- entry point
if st.session_state["view"] == "landing":
    render_landing(enter_app)
    st.stop()

api_key = get_api_key()

with st.container(key="appbar"):
    brand_col, home_col, settings_col = st.columns([1, 0.17, 0.21], vertical_alignment="center", wrap=False)
    with brand_col:
        st.markdown(
            f'<div class="ws-brand"><span class="brand-mark">{LOGO_SVG}</span>'
            '<span class="ws-brand-text"><span class="ws-brand-name">Smart Kitchen AI</span>'
            '<span class="ws-brand-sub">Kitchen Studio</span></span></div>',
            unsafe_allow_html=True,
        )
    with home_col:
        st.button("Home", icon=":material/home:", key="nav_home", on_click=go_home, width="stretch")
    with settings_col:
        with st.popover("Settings", icon=":material/tune:", width="stretch"):
            st.markdown("**Preferences**")
            if api_key:
                st.markdown('<span class="pref-badge">Gemini connected</span>', unsafe_allow_html=True)
            else:
                st.markdown('<p class="pref-note">Add a Gemini API key below to start cooking.</p>', unsafe_allow_html=True)
            st.caption(f"Model · {MODEL_ID}")
            if "servings" not in st.session_state:
                st.session_state["servings"] = 2
            servings = st.slider("Default servings", 1, 8, key="servings")
            st.toggle("Developer JSON", key="show_raw_json", help="Show the raw Gemini response under each result.")
            st.divider()
            st.button(
                "Reset workspace",
                icon=":material/restart_alt:",
                key="reset_workspace",
                on_click=reset_workspace,
                width="stretch",
                help="Clears generated results and the uploaded photo from this session.",
            )
            st.markdown('<p class="pref-note">Reset only clears this browser session.</p>', unsafe_allow_html=True)

show_raw_json = bool(st.session_state.get("show_raw_json", False))
if "servings" not in st.session_state:
    st.session_state["servings"] = 2
servings = st.session_state["servings"]

st.markdown(
    '<div class="ws-intro"><span class="eyebrow">Kitchen studio</span>'
    '<h1 class="ws-title">What are we <em>cooking</em> today?</h1>'
    '<p class="ws-sub">Snap what&rsquo;s in your fridge, cook with what you already have, '
    "or plan a dish and let us write the shopping list.</p></div>",
    unsafe_allow_html=True,
)

if not api_key:
    with st.container(key="connect_card"):
        st.markdown(
            "<h3>Connect Gemini to start cooking</h3>"
            "<p>This workspace needs a Google Gemini API key. Paste one below for this session — "
            "it stays in your browser session and is never stored on the server.</p>",
            unsafe_allow_html=True,
        )
        entered_key = st.text_input(
            "Gemini API key",
            type="password",
            placeholder="Paste your API key (starts with AIza...)",
            key="api_key_input",
            label_visibility="collapsed",
        )
        if entered_key.strip():
            st.session_state["user_api_key"] = entered_key.strip()
            st.rerun()
        st.markdown(
            "[Get a free Gemini API key ↗](https://aistudio.google.com/apikey)",
            unsafe_allow_html=True,
        )
    st.stop()

client = genai.Client(api_key=api_key)

TAB_LABELS = {
    "scan": ":material/photo_camera: Scan",
    "recipes": ":material/restaurant_menu: Recipes",
    "shopping": ":material/shopping_cart: Shopping",
}
with st.container(key="ws_nav"):
    active_tab = st.segmented_control(
        "Workspace tool",
        options=["scan", "recipes", "shopping"],
        format_func=lambda value: TAB_LABELS[value],
        default="scan",
        key="workspace_tab",
        selection_mode="single",
        required=True,
        label_visibility="collapsed",
        width="stretch",
    )
active_tab = active_tab or "scan"

with st.container(key="ws_panel"):
    if active_tab == "scan":
        render_photo_tab(show_raw_json)
    elif active_tab == "recipes":
        render_recipes_tab(show_raw_json, servings)
    else:
        render_shopping_tab(show_raw_json, servings)
