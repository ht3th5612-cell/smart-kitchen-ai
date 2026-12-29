import hashlib
import html
import json
import os
import re

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image, ImageOps

from i18n import LANG_NAMES, get_lang, tr, toggle_lang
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

if "lang" not in st.session_state:
    st.session_state["lang"] = "en"
lang = get_lang()

_lang_marker = '<span class="lang-marker-my" aria-hidden="true"></span>' if lang == "my" else ""
st.markdown(f"<style>{GLOBAL_CSS}</style>{_lang_marker}", unsafe_allow_html=True)

MODEL_ID = (os.getenv("GEMINI_MODEL") or "gemini-3.5-flash-lite").strip()
CLEAR_KEYS = [
    "photo_result",
    "photo_result_lang",
    "photo_sig",
    "photo_run_id",
    "photo_upload",
    "text_result",
    "text_result_lang",
    "text_result_source",
    "text_input_count",
    "text_run_id",
    "menu_result",
    "menu_result_lang",
    "menu_name_fallback",
    "menu_run_id",
    "voice_recipes_sig",
    "voice_recipes_note",
    "voice_dish_sig",
    "voice_dish_note",
]

LANGUAGE_DIRECTIVES = {
    "en": (
        "Write all human-readable text values (such as recipe names, ingredient names, "
        "missing ingredients, steps and messages) in natural English. "
        "The user may write ingredients or dish names in English or Myanmar (Burmese) — understand both. "
        "Keep the JSON keys exactly as specified."
    ),
    "my": (
        "Write all human-readable text values (such as recipe names, ingredient names, "
        "missing ingredients, steps and messages) in natural Myanmar (Burmese) language. "
        "The user may write ingredients or dish names in Myanmar (Burmese) or English — understand both. "
        "Keep the JSON keys exactly as specified in English."
    ),
}

VOICE_PROMPTS = {
    "ingredients": (
        "Transcribe the following audio. The speaker may speak Myanmar (Burmese), English, or a mix of both. "
        "They are listing ingredients they have at home. Return a JSON object with a single key 'transcription' "
        "whose value is a concise comma-separated list of the ingredients in the language(s) spoken. "
        "Do not translate, do not add commentary, and do not add extra keys."
    ),
    "dish": (
        "Transcribe the following audio. The speaker may speak Myanmar (Burmese), English, or a mix of both. "
        "They are saying the name of a dish they want to cook. Return a JSON object with a single key "
        "'transcription' whose value is just the dish name in the language spoken. "
        "Do not translate, do not add commentary, and do not add extra keys."
    ),
}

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


def count_input_items(text: str) -> int:
    parts = re.split(r"[,၊;_\n]+", text or "")
    return len([part for part in parts if part.strip()])


# Ordered so longer / more specific Myanmar words match before shorter ones.
INGREDIENT_ICONS = [
    ("egg", "🥚"), ("ကြက်ဥ", "🥚"), ("ဥ", "🥚"),
    ("ကြက်သွန်ဖြူ", "🧄"), ("garlic", "🧄"),
    ("ကြက်သွန်", "🧅"), ("onion", "🧅"),
    ("tomato", "🍅"), ("ခရမ်းချင်း", "🍅"),
    ("chicken", "🍗"), ("ကြက်", "🍗"), ("beef", "🥩"), ("အမဲ", "🥩"), ("steak", "🥩"),
    ("pork", "🥓"), ("ဝက်", "🥓"),
    ("fish", "🐟"), ("ငါး", "🐟"), ("salmon", "🐟"), ("shrimp", "🍤"), ("ပုစွန်", "🍤"),
    ("prawn", "🍤"),
    ("milk", "🥛"), ("နို့", "🥛"),
    ("ထောပတ်သီး", "🥑"), ("avocado", "🥑"),
    ("cheese", "🧀"), ("ဒိန်ခဲ", "🧀"), ("feta", "🧀"),
    ("ထောပတ်", "🧈"), ("butter", "🧈"),
    ("bread", "🍞"), ("ပေါင်မုန့်", "🍞"),
    ("rice", "🍚"), ("ထမင်း", "🍚"),
    ("pasta", "🍝"), ("noodle", "🍜"), ("ခေါက်ဆွဲ", "🍜"),
    ("potato", "🥔"), ("အာလူး", "🥔"),
    ("carrot", "🥕"), ("မုန်လာဥ", "🥕"),
    ("spinach", "🥬"), ("ဟင်းနုနွယ်", "🥬"), ("lettuce", "🥬"), ("ဆလပ်ရွက်", "🥬"),
    ("ငရုတ်သီး", "🌶️"), ("chili", "🌶️"), ("pepper", "🫑"), ("ငရုတ်", "🫑"),
    ("mushroom", "🍄"), ("မှို", "🍄"),
    ("lemon", "🍋"), ("lime", "🍈"), ("သံပုရာ", "🍋"),
    ("corn", "🌽"), ("ပြောင်း", "🌽"), ("broccoli", "🥦"), ("ဘရိုကိုလီ", "🥦"),
    ("cucumber", "🥒"), ("သခွားသီး", "🥒"),
    ("yogurt", "🥣"), ("ဒိန်ချဉ်", "🥣"),
    ("oil", "🫒"), ("ဆီ", "🫒"), ("salt", "🧂"), ("ဆား", "🧂"),
    ("flour", "🌾"), ("မှုန့်", "🌾"),
    ("bean", "🫘"), ("ပဲ", "🫘"), ("tofu", "🧊"), ("တို့ဟူး", "🧊"),
    ("herb", "🌿"), ("ဆေးဖက်ဝင်", "🌿"),
    ("banana", "🍌"), ("ငှက်ပျောသီး", "🍌"),
    ("apple", "🍎"), ("ပန်းသီး", "🍎"),
    ("berry", "🍓"), ("ဘယ်ရီ", "🍓"),
    ("honey", "🍯"), ("ပျားရည်", "🍯"),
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
        f'<div class="detected-card"><div class="detected-head">{tr("detected_ingredients")}'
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
        f'<div class="stat-tile"><div class="stat-value">{len(recipes)}</div>'
        f'<div class="stat-label">{tr("stat_menus")}</div></div>'
        f'<div class="stat-tile"><div class="stat-value">{avg_html}</div>'
        f'<div class="stat-label">{tr("stat_avg_cal")}</div></div>'
        f'<div class="stat-tile"><div class="stat-value">{input_count}</div>'
        f'<div class="stat-label">{tr("stat_input")}</div></div>'
        "</div>"
    )


def results_lang_notice(result_lang_key: str) -> None:
    result_lang = st.session_state.get(result_lang_key)
    current = get_lang()
    if result_lang and result_lang != current:
        old_name = LANG_NAMES.get(result_lang, result_lang)
        new_name = LANG_NAMES.get(current, current)
        st.markdown(
            f'<div class="lang-note">🌐 {esc(tr("results_lang_note", old=old_name, new=new_name))}</div>',
            unsafe_allow_html=True,
        )


def render_recipe_cards(recipes: list, missing_key: str, run_id: str, show_raw_json: bool = False):
    if not isinstance(recipes, list):
        recipes = []
    recipes = [r for r in recipes if isinstance(r, dict)]
    if not recipes:
        st.info(tr("recipes_empty"))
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
            pills += f'<span class="pill">{tr("match_pill", pct=esc(match_pct))}</span>'
        if cook_time is not None:
            pills += f'<span class="pill pill-gold">{tr("cook_min", mins=esc(cook_time))}</span>'

        with st.container(key=f"rcard_{run_id}_{idx}"):
            st.markdown(
                f'<div class="recipe-top"><div class="recipe-index">{idx:02d}</div>'
                f'<div><h3 class="recipe-title">{name}</h3><div class="pill-row">{pills}</div></div></div>',
                unsafe_allow_html=True,
            )
            left, right = st.columns([0.82, 1.5], gap="large", wrap=False)
            with left:
                with st.container(key=f"needbox_{run_id}_{idx}"):
                    label = tr("ingredients_to_add") if missing_key == "missing_ingredients" else tr("extra_items_needed")
                    st.markdown(f'<div class="mini-label">{label}</div>', unsafe_allow_html=True)
                    if missing:
                        for item_idx, item in enumerate(missing):
                            st.checkbox(str(item), key=f"{run_id}_{missing_key}_{idx}_{item_idx}")
                    else:
                        st.markdown(
                            f'<div class="need-empty">{ICON_CHECK} {tr("have_everything")}</div>',
                            unsafe_allow_html=True,
                        )
            with right:
                st.markdown(f'<div class="mini-label">{tr("how_to_make")}</div>', unsafe_allow_html=True)
                html_steps = steps_html(steps)
                if html_steps:
                    st.markdown(html_steps, unsafe_allow_html=True)
                else:
                    st.caption(tr("no_steps"))


def _audio_signature(audio) -> str:
    try:
        raw = audio.getvalue() if hasattr(audio, "getvalue") else audio.read()
        return f"{getattr(audio, 'name', 'audio')}:{len(raw)}:{hashlib.md5(raw).hexdigest()}"
    except Exception:
        return f"{getattr(audio, 'name', 'audio')}:{getattr(audio, 'size', 0)}"


def transcribe_audio(audio, purpose: str) -> tuple[str | None, str | None]:
    try:
        raw = audio.getvalue() if hasattr(audio, "getvalue") else audio.read()
    except Exception:
        return None, None
    if not raw:
        return None, None
    mime = getattr(audio, "type", None) or "audio/wav"
    if not isinstance(mime, str) or not mime.startswith("audio/"):
        mime = "audio/wav"
    try:
        audio_part = types.Part.from_bytes(data=raw, mime_type=mime)
    except Exception as exc:
        return None, str(exc)
    with st.spinner(tr("voice_processing")):
        data, error = request_gemini_json([VOICE_PROMPTS[purpose], audio_part])
    if error:
        return None, error
    if not data:
        return None, None
    text = str(data.get("transcription", "")).strip()
    return (text or None), None


def process_voice_input(
    audio_key: str,
    sig_key: str,
    text_key: str,
    purpose: str,
    note_key: str,
    filled_msg_key: str,
) -> None:
    """Transcribe a newly recorded voice clip and fill the matching text widget."""
    audio = st.session_state.get(audio_key)
    if audio is None:
        if st.session_state.get(sig_key):
            st.session_state[sig_key] = ""
        return
    sig = _audio_signature(audio)
    if st.session_state.get(sig_key) == sig:
        return
    st.session_state[sig_key] = sig
    transcript, error = transcribe_audio(audio, purpose)
    if transcript:
        st.session_state[text_key] = transcript
        st.session_state[note_key] = ("ok", tr(filled_msg_key))
    else:
        if error:
            message = tr("err_location") if error == tr("err_location") else f"{tr('err_voice_generic')} {error}"
        else:
            message = tr("voice_failed")
        st.session_state[note_key] = ("err", message)


def _voice_box(audio_key: str, box_key: str, label: str, hint: str, note_key: str) -> None:
    with st.container(key=box_key):
        st.markdown(f'<div class="voice-title">🎙️ {label}</div>', unsafe_allow_html=True)
        st.audio_input(label, key=audio_key, label_visibility="collapsed")
        st.markdown(f'<div class="voice-hint">{hint}</div>', unsafe_allow_html=True)
        note = st.session_state.get(note_key)
        if isinstance(note, (tuple, list)) and len(note) == 2:
            kind, text = note
            css = "ok" if kind == "ok" else "err"
            st.markdown(f'<div class="voice-note {css}">{esc(text)}</div>', unsafe_allow_html=True)


def render_photo_tab(show_raw_json: bool):
    with st.container(key="scan_input"):
        st.markdown(
            panel_head(
                ICON_CAMERA,
                "",
                tr("scan_title"),
                tr("scan_text"),
            ),
            unsafe_allow_html=True,
        )
        uploaded = st.file_uploader(
            tr("scan_uploader_label"),
            type=["jpg", "jpeg", "png", "webp"],
            key="photo_upload",
            label_visibility="collapsed",
            max_upload_size=10,
        )
        if not uploaded:
            st.markdown(
                '<div class="tips-grid">'
                f'<div class="tip"><span class="tip-ic">{ICON_CAMERA}</span><span><b>{tr("scan_tip1_title")}</b>{tr("scan_tip1_text")}</span></div>'
                f'<div class="tip"><span class="tip-ic">{ICON_CLOCK}</span><span><b>{tr("scan_tip2_title")}</b>{tr("scan_tip2_text")}</span></div>'
                f'<div class="tip"><span class="tip-ic">{ICON_CHECK}</span><span><b>{tr("scan_tip3_title")}</b>{tr("scan_tip3_text")}</span></div>'
                "</div>",
                unsafe_allow_html=True,
            )

    if not uploaded:
        return

    try:
        image = ImageOps.exif_transpose(Image.open(uploaded)).convert("RGB")
    except Exception:
        st.error(tr("err_image"))
        return

    file_sig = f"{uploaded.name}:{uploaded.size}:{getattr(uploaded, 'file_id', '')}"
    st.markdown(
        f'<div class="section-mini"><h3>{tr("ready_title")}</h3><span>{tr("ready_sub")}</span></div>',
        unsafe_allow_html=True,
    )
    with st.container(key="scan_preview"):
        img_col, act_col = st.columns([0.9, 1.1], gap="large", vertical_alignment="center", wrap=False)
        with img_col:
            st.image(image, width="stretch")
        with act_col:
            st.markdown(
                f'<div class="mini-label">{tr("fridge_photo_label")}</div>'
                '<p style="color:var(--muted);font-size:.95rem;line-height:1.65;margin:0 0 1rem;">'
                f'{tr("fridge_photo_text")}</p>',
                unsafe_allow_html=True,
            )
            analyze = st.button(
                tr("analyze_photo"),
                type="primary",
                icon=":material/auto_awesome:",
                key="btn_photo",
                width="stretch",
            )

    if analyze:
        current_lang = get_lang()
        prompt = (
            "Analyze this fridge image. Return JSON with keys: "
            "detected_ingredients (list of strings), "
            "recipes (list of objects with name, cook_time_mins, estimated_calories, "
            "missing_ingredients, steps). "
            + LANGUAGE_DIRECTIVES[current_lang]
        )
        with st.spinner(tr("spinner_scan")):
            data = call_gemini_json([prompt, image])
        if data:
            st.session_state["photo_result"] = data
            st.session_state["photo_result_lang"] = current_lang
            st.session_state["photo_sig"] = file_sig
            st.session_state["photo_run_id"] = st.session_state.get("photo_run_id", 0) + 1

    if "photo_result" in st.session_state and st.session_state.get("photo_sig") == file_sig:
        data = st.session_state["photo_result"]
        detected_html = detected_card(data.get("detected_ingredients") or [])
        st.markdown(
            f'<div class="results-head"><span class="eyebrow">{tr("scan_complete")}</span>'
            f'<h2 class="results-title">{tr("scan_results_title")}</h2></div>' + detected_html,
            unsafe_allow_html=True,
        )
        results_lang_notice("photo_result_lang")
        st.markdown(
            f'<div class="section-mini"><h3>{tr("recipes_you_can_make")}</h3><span>{tr("based_on_scan")}</span></div>',
            unsafe_allow_html=True,
        )
        render_recipe_cards(
            data.get("recipes", []),
            "missing_ingredients",
            f"photo_{st.session_state.get('photo_run_id', 0)}",
        )
        if show_raw_json:
            with st.expander(tr("raw_json")):
                st.json(data)


def render_recipes_tab(show_raw_json: bool, servings: int):
    with st.container(key="finder_input"):
        st.markdown(
            panel_head(
                ICON_PAN,
                "warm",
                tr("recipes_title"),
                tr("recipes_text", servings=servings),
            ),
            unsafe_allow_html=True,
        )
        process_voice_input(
            "voice_recipes",
            "voice_recipes_sig",
            "ingredients_input",
            "ingredients",
            "voice_recipes_note",
            "voice_filled_recipes",
        )
        ingredients_text = st.text_area(
            tr("recipes_title"),
            placeholder=tr("ingredients_placeholder"),
            height=110,
            label_visibility="collapsed",
            key="ingredients_input",
        )
        _voice_box(
            "voice_recipes",
            "voice_recipes_box",
            tr("voice_recipes_label"),
            tr("voice_recipes_hint"),
            "voice_recipes_note",
        )
        discover = st.button(
            tr("find_recipes"),
            type="primary",
            icon=":material/restaurant_menu:",
            key="btn_text",
            width="stretch",
        )

    if discover:
        if not ingredients_text.strip():
            st.warning(tr("enter_ingredient"))
        else:
            current_lang = get_lang()
            prompt = (
                f"Given available ingredients (written in English and/or Myanmar/Burmese): {ingredients_text}. "
                f"Suggest 3 cookable menus for {servings} servings. Return JSON with key recipes "
                "(list of objects with name, match_percentage, estimated_calories, "
                "extra_ingredients_needed, steps). "
                + LANGUAGE_DIRECTIVES[current_lang]
            )
            with st.spinner(tr("spinner_recipes")):
                data = call_gemini_json(prompt)
            if data:
                st.session_state["text_result"] = data
                st.session_state["text_result_lang"] = current_lang
                st.session_state["text_result_source"] = ingredients_text.strip()
                st.session_state["text_input_count"] = count_input_items(ingredients_text)
                st.session_state["text_run_id"] = st.session_state.get("text_run_id", 0) + 1

    if "text_result" in st.session_state:
        data = st.session_state["text_result"]
        recipes = data.get("recipes", [])
        if not isinstance(recipes, list):
            recipes = []
        recipes = [r for r in recipes if isinstance(r, dict)]
        st.markdown(
            f'<div class="results-head"><span class="eyebrow">{tr("menu_ideas")}</span>'
            f'<h2 class="results-title">{tr("recipes_results_title")}</h2></div>',
            unsafe_allow_html=True,
        )
        results_lang_notice("text_result_lang")
        st.markdown(stat_tiles(recipes, st.session_state.get("text_input_count", 0)), unsafe_allow_html=True)
        source = st.session_state.get("text_result_source")
        if source:
            st.markdown(
                f'<div class="source-line">🧺 {tr("based_on")} <strong>{esc(source)}</strong></div>',
                unsafe_allow_html=True,
            )
        render_recipe_cards(
            recipes,
            "extra_ingredients_needed",
            f"text_{st.session_state.get('text_run_id', 0)}",
        )
        if show_raw_json:
            with st.expander(tr("raw_json")):
                st.json(data)


def render_shopping_tab(show_raw_json: bool, servings: int):
    with st.container(key="shopping_input"):
        st.markdown(
            panel_head(
                ICON_CART,
                "gold",
                tr("shopping_title"),
                tr("shopping_text", servings=servings),
            ),
            unsafe_allow_html=True,
        )
        process_voice_input(
            "voice_dish",
            "voice_dish_sig",
            "dish_name",
            "dish",
            "voice_dish_note",
            "voice_filled_dish",
        )
        dish_name = st.text_input(
            tr("shopping_title"),
            placeholder=tr("dish_placeholder"),
            label_visibility="collapsed",
            key="dish_name",
        )
        _voice_box(
            "voice_dish",
            "voice_dish_box",
            tr("voice_dish_label"),
            tr("voice_dish_hint"),
            "voice_dish_note",
        )
        create = st.button(
            tr("create_list"),
            type="primary",
            icon=":material/shopping_basket:",
            key="btn_menu",
            width="stretch",
        )

    if create:
        if not dish_name.strip():
            st.warning(tr("enter_dish"))
        else:
            current_lang = get_lang()
            prompt = (
                f"For the dish '{dish_name}' ({servings} servings), which may be written in English or "
                "Myanmar (Burmese), return JSON with keys: "
                "menu_name, servings, estimated_calories_per_serving, "
                "ingredients (list of {item, quantity}), steps (list of strings). "
                + LANGUAGE_DIRECTIVES[current_lang]
            )
            with st.spinner(tr("spinner_shopping")):
                data = call_gemini_json(prompt)
            if data:
                st.session_state["menu_result"] = data
                st.session_state["menu_result_lang"] = current_lang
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
            f'<span class="eyebrow">{tr("shop_eyebrow")}</span>'
            f'<h2 class="menu-title">{esc(display_name)}</h2>'
            f'<div class="menu-meta"><span class="pill">{tr("servings_pill", count=result_servings)}</span>'
            f'<span class="pill pill-warm">{tr("kcal_serving", calories=calories)}</span></div>',
            unsafe_allow_html=True,
        )
        results_lang_notice("menu_result_lang")
        st.markdown(f'<div class="mini-label">{tr("ingredients_label")}</div>', unsafe_allow_html=True)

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
            st.caption(tr("no_ingredients"))

        if lines:
            safe_filename = re.sub(r"[^a-z0-9]+", "_", str(fallback_name).lower()).strip("_") or "shopping"
            st.download_button(
                tr("download_list"),
                data="\n".join(lines),
                file_name=f"{safe_filename}_shopping_list.md",
                mime="text/markdown",
                icon=":material/download:",
                width="stretch",
            )
            with st.expander(tr("copy_expander")):
                st.caption(tr("copy_caption"))
                st.code("\n".join(lines), language=None)

        html_steps = steps_html(steps)
        if html_steps:
            st.markdown(f'<hr class="card-divider"><div class="mini-label">{tr("how_to_cook")}</div>', unsafe_allow_html=True)
            st.markdown(html_steps, unsafe_allow_html=True)

        if show_raw_json:
            with st.expander(tr("raw_json")):
                st.json(data)


def request_gemini_json(contents) -> tuple[dict | None, str | None]:
    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=contents,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        return parse_json_response(response.text), None
    except Exception as exc:
        message = str(exc)
        if "location is not supported" in message.lower():
            return None, tr("err_location")
        return None, message


def call_gemini_json(contents, error_key: str = "err_generic") -> dict | None:
    data, error = request_gemini_json(contents)
    if error:
        if error == tr("err_location"):
            st.error(error)
        else:
            st.error(f"{tr(error_key)} {error}")
    return data


# ---------------------------------------------------------------- entry point
if st.session_state["view"] == "landing":
    render_landing(enter_app)
    st.stop()

api_key = get_api_key()

with st.container(key="appbar"):
    brand_col, home_col, lang_col, settings_col = st.columns(
        [1, 0.15, 0.17, 0.2], vertical_alignment="center", wrap=False
    )
    with brand_col:
        st.markdown(
            f'<div class="ws-brand"><span class="brand-mark">{LOGO_SVG}</span>'
            f'<span class="ws-brand-text"><span class="ws-brand-name">Smart Kitchen AI</span>'
            f'<span class="ws-brand-sub">{tr("brand_sub")}</span></span></div>',
            unsafe_allow_html=True,
        )
    with home_col:
        st.button(tr("home"), icon=":material/home:", key="nav_home", on_click=go_home, width="stretch")
    with lang_col:
        st.button(
            tr("lang_toggle"),
            icon=":material/translate:",
            key="app_lang_toggle",
            on_click=toggle_lang,
            help=tr("lang_toggle_help"),
            width="stretch",
        )
    with settings_col:
        with st.popover(tr("settings"), icon=":material/tune:", width="stretch"):
            st.markdown(f"**{tr('prefs_title')}**")
            if api_key:
                st.markdown(f'<span class="pref-badge">{tr("gemini_connected")}</span>', unsafe_allow_html=True)
            else:
                st.markdown(f'<p class="pref-note">{tr("gemini_missing_note")}</p>', unsafe_allow_html=True)
            st.caption(f"{tr('model_label')} · {MODEL_ID}")
            if "servings" not in st.session_state:
                st.session_state["servings"] = 2
            servings = st.slider(tr("default_servings"), 1, 8, key="servings")
            st.toggle(tr("dev_json"), key="show_raw_json", help=tr("dev_json_help"))
            st.divider()
            st.button(
                tr("reset_workspace"),
                icon=":material/restart_alt:",
                key="reset_workspace",
                on_click=reset_workspace,
                width="stretch",
                help=tr("reset_help"),
            )
            st.markdown(f'<p class="pref-note">{tr("reset_note")}</p>', unsafe_allow_html=True)

show_raw_json = bool(st.session_state.get("show_raw_json", False))
if "servings" not in st.session_state:
    st.session_state["servings"] = 2
servings = st.session_state["servings"]

st.markdown(
    f'<div class="ws-intro"><span class="eyebrow">{tr("ws_eyebrow")}</span>'
    f'<h1 class="ws-title">{tr("ws_title")}</h1>'
    f'<p class="ws-sub">{tr("ws_sub")}</p></div>',
    unsafe_allow_html=True,
)

if not api_key:
    with st.container(key="connect_card"):
        st.markdown(
            f"<h3>{tr('connect_title')}</h3>"
            f"<p>{tr('connect_text')}</p>",
            unsafe_allow_html=True,
        )
        entered_key = st.text_input(
            "Gemini API key",
            type="password",
            placeholder=tr("gemini_key_placeholder"),
            key="api_key_input",
            label_visibility="collapsed",
        )
        if entered_key.strip():
            st.session_state["user_api_key"] = entered_key.strip()
            st.rerun()
        st.markdown(
            f"[{tr('get_key_link')}](https://aistudio.google.com/apikey)",
            unsafe_allow_html=True,
        )
    st.stop()

client = genai.Client(api_key=api_key)

TAB_LABELS = {
    "scan": f":material/photo_camera: {tr('tab_scan')}",
    "recipes": f":material/restaurant_menu: {tr('tab_recipes')}",
    "shopping": f":material/shopping_cart: {tr('tab_shopping')}",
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
