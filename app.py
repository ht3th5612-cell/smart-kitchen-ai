import html
import json
import os
import re
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image, ImageOps

load_dotenv()

st.set_page_config(
    page_title="Smart Kitchen AI",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="auto",
)

st.markdown(
    """
    <style>
        :root {
            --navy: #17324d;
            --navy-dark: #10263a;
            --teal: #0e7c7b;
            --teal-light: #e8f4f3;
            --cream: #f7f5ef;
            --border: #e5e9e7;
            --muted: #68768a;
        }
        html, body, [class*="css"] {
            font-family: Inter, "Segoe UI", Arial, sans-serif;
        }
        .stApp {
            background: var(--cream);
        }
        [data-testid="stHeader"] {
            background: transparent;
        }
        [data-testid="stToolbar"] {
            right: 1rem;
        }
        [data-testid="stSidebar"] {
            background: #ffffff;
            border-right: 1px solid var(--border);
        }
        [data-testid="stSidebar"] > div:first-child {
            padding-top: 1.25rem;
        }
        [data-testid="stMainBlockContainer"] {
            max-width: 1180px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        .hero-box {
            position: relative;
            overflow: hidden;
            padding: 2.1rem 2.25rem;
            border-radius: 20px;
            background: linear-gradient(120deg, var(--navy-dark), var(--navy) 72%, #24506e);
            color: #ffffff;
            margin-bottom: 1.5rem;
            box-shadow: 0 14px 34px rgba(16, 38, 58, 0.14);
        }
        .hero-box::after {
            content: "";
            position: absolute;
            width: 210px;
            height: 210px;
            right: -70px;
            top: -95px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.06);
            border: 38px solid rgba(255, 255, 255, 0.035);
        }
        .hero-kicker {
            color: #9ed4d1;
            text-transform: uppercase;
            letter-spacing: 0.14em;
            font-size: 0.72rem;
            font-weight: 800;
            margin-bottom: 0.6rem;
        }
        .hero-title {
            margin: 0;
            color: #ffffff;
            font-size: 2.15rem;
            line-height: 1.15;
            letter-spacing: -0.035em;
        }
        .hero-copy {
            max-width: 650px;
            margin: 0.75rem 0 0;
            color: #dbe8ef;
            font-size: 1rem;
        }
        .recipe-card {
            padding: 1.25rem 1.35rem;
            border-radius: 16px;
            background: #ffffff;
            border: 1px solid var(--border);
            box-shadow: 0 6px 18px rgba(20, 45, 62, 0.055);
            margin-bottom: 1rem;
        }
        .pill {
            display: inline-block;
            padding: 0.28rem 0.68rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            background: var(--teal-light);
            color: #24645e;
            margin-right: 0.4rem;
        }
        [data-testid="stTabs"] {
            background: #ffffff;
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 0.35rem 0.75rem 0.25rem;
            box-shadow: 0 5px 16px rgba(20, 45, 62, 0.04);
        }
        [data-baseweb="tab-list"] {
            gap: 1.5rem;
        }
        [data-baseweb="tab"] {
            height: 3.25rem;
            color: var(--muted);
            font-weight: 700;
        }
        [aria-selected="true"][data-baseweb="tab"] {
            color: var(--teal);
            border-bottom-color: var(--teal);
        }
        [data-testid="stTab"] {
            background: #ffffff;
            padding: 1.25rem 0.25rem 0.25rem;
        }
        .stButton > button,
        [data-testid="stDownloadButton"] > button {
            border-radius: 10px;
            min-height: 2.75rem;
            border: 1px solid #dbe3df;
            font-weight: 700;
            box-shadow: none;
        }
        .stButton > button[kind="primary"],
        [data-testid="stDownloadButton"] > button {
            background: var(--teal);
            border-color: var(--teal);
            color: #ffffff;
        }
        .stButton > button[kind="primary"]:hover,
        [data-testid="stDownloadButton"] > button:hover {
            background: #0b6968;
            border-color: #0b6968;
            color: #ffffff;
        }
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea {
            border-radius: 10px;
            border: 1px solid #dce4e1;
            background: #ffffff;
        }
        [data-testid="stFileUploader"] {
            border: 1px dashed #becbc6;
            border-radius: 14px;
            background: #ffffff;
            padding: 0.6rem;
        }
        [data-testid="stMetric"] {
            background: #ffffff;
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 1rem;
        }
        [data-testid="stImage"] {
            border-radius: 14px;
            overflow: hidden;
        }
        div[data-testid="stAlert"] {
            border-radius: 12px;
        }
        hr {
            border-color: var(--border);
        }
        @media (max-width: 700px) {
            [data-testid="stMainBlockContainer"] {
                padding-top: 0.75rem;
                padding-left: 1rem;
                padding-right: 1rem;
            }
            .hero-box {
                padding: 1.25rem;
                border-radius: 16px;
                margin-bottom: 1rem;
            }
            .hero-kicker {
                font-size: 0.66rem;
            }
            .hero-title {
                font-size: 1.5rem;
            }
            .hero-copy {
                font-size: 0.92rem;
            }
            [data-testid="stTabs"] {
                padding: 0.25rem 0.35rem 0.15rem;
            }
            [data-baseweb="tab-list"] {
                gap: 0.15rem;
                overflow-x: auto;
                flex-wrap: nowrap;
            }
            [data-baseweb="tab"] {
                font-size: 0.8rem;
                padding: 0 0.55rem;
                white-space: nowrap;
            }
            [data-testid="stTab"] {
                padding: 0.9rem 0.15rem 0.15rem;
            }
            .recipe-card {
                padding: 1rem;
                border-radius: 14px;
            }
            .pill {
                margin-bottom: 0.3rem;
            }
            .stButton > button,
            [data-testid="stDownloadButton"] > button {
                width: 100%;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

MODEL_ID = (os.getenv("GEMINI_MODEL") or "gemini-3.5-flash-lite").strip()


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


def to_number(value, default: float = 0.0) -> float:
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        match = re.search(r"[-+]?\d*\.?\d+", value)
        if match:
            return float(match.group(0))
    return default


api_key = get_api_key()
with st.sidebar:
    st.markdown(
        """
        <div style="padding:0.15rem 0 1.1rem;">
            <div style="font-size:1.6rem;font-weight:800;color:#17324d;letter-spacing:-0.03em;">
                Smart Kitchen
            </div>
            <div style="color:#7a8796;font-size:0.82rem;margin-top:0.15rem;">
                AI meal planning workspace
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.header("Preferences")
    st.caption(f"Active model  •  {MODEL_ID}")
    if not api_key:
        st.markdown("**Connect Gemini**")
        entered_key = st.text_input(
            "Gemini API key",
            type="password",
            placeholder="Paste your API key",
            key="api_key_input",
            help="Needed once per session if the server has no GEMINI_API_KEY configured.",
        )
        if entered_key.strip():
            st.session_state["user_api_key"] = entered_key.strip()
            api_key = entered_key.strip()
        st.markdown("[Get a free Gemini API key](https://aistudio.google.com/apikey)")
        st.divider()
    servings = st.slider("Default servings", min_value=1, max_value=8, value=2)
    show_raw_json = st.toggle("Developer JSON", value=False)
    st.divider()
    st.markdown(
        "<div style='color:#68768a;font-size:0.82rem;'>"
        "<strong style='color:#17324d;'>Quick tips</strong><br>"
        "Use a clear fridge photo for accurate detection.<br>"
        "Separate text ingredients with commas."
        "</div>",
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="hero-box">
        <div class="hero-kicker">AI-powered meal planning</div>
        <h1 class="hero-title">Cook smarter with what you have.</h1>
        <p class="hero-copy">Detect ingredients, discover recipes, and create an organized shopping list in seconds.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if not api_key:
    st.warning(
        "Add `GEMINI_API_KEY` to `.env`, to Streamlit Cloud Secrets, "
        "or paste it in the sidebar."
    )
    st.stop()

client = genai.Client(api_key=api_key)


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


def call_gemini_json(contents) -> dict | None:
    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=contents,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
            ),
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
            st.error(f"Could not generate structured response: {message}")
        return None


def render_recipe_cards(recipes: list[dict], missing_key: str, run_id: str):
    if not recipes:
        st.info("No recipes returned.")
        return

    for idx, r in enumerate(recipes, start=1):
        name = html.escape(str(r.get("name", f"Recipe {idx}")))
        calories = r.get("estimated_calories", "N/A")
        match_pct = r.get("match_percentage")
        cook_time = r.get("cook_time_mins")
        missing = r.get(missing_key) or []
        steps = r.get("steps") or []

        badges = [f'<span class="pill">🔥 {html.escape(str(calories))} kcal</span>']
        if match_pct is not None:
            badges.append(f'<span class="pill">🎯 {html.escape(str(match_pct))}% match</span>')
        if cook_time is not None:
            badges.append(f'<span class="pill">⏱️ {html.escape(str(cook_time))} mins</span>')

        st.markdown(
            f'<div class="recipe-card"><h4 style="margin:0 0 0.5rem 0;">{idx}. {name}</h4>'
            f'{"".join(badges)}</div>',
            unsafe_allow_html=True,
        )

        col_a, col_b = st.columns([1, 1.4])
        with col_a:
            st.markdown("**Missing / Extra Items**")
            if missing:
                for item_idx, item in enumerate(missing):
                    st.checkbox(str(item), key=f"{run_id}_{missing_key}_{idx}_{item_idx}")
            else:
                st.caption("Nothing extra needed.")
        with col_b:
            st.markdown("**Steps**")
            for s_idx, step in enumerate(steps, start=1):
                st.write(f"{s_idx}. {step}")


tab1, tab2, tab3 = st.tabs([
    "Scan ingredients",
    "Find recipes",
    "Build a shopping list",
])

with tab1:
    uploaded = st.file_uploader(
        "Fridge or ingredient photo",
        type=["jpg", "jpeg", "png", "webp"],
    )
    if uploaded:
        try:
            image = ImageOps.exif_transpose(Image.open(uploaded)).convert("RGB")
        except Exception:
            st.error("Could not read that image. Please upload a JPG, PNG, or WebP photo.")
            st.stop()

        file_sig = f"{uploaded.name}:{uploaded.size}:{getattr(uploaded, 'file_id', '')}"
        c1, c2 = st.columns([1, 2])
        with c1:
            st.image(image, caption="Current upload", width="stretch")
        with c2:
            if st.button("Analyze photo", type="primary", key="btn_photo", width="stretch"):
                prompt = (
                    "Analyze this fridge image. Return JSON with keys: "
                    "detected_ingredients (list of strings), "
                    "recipes (list of objects with name, cook_time_mins, estimated_calories, missing_ingredients, steps)."
                )
                with st.spinner("Analyzing photo..."):
                    data = call_gemini_json([prompt, image])
                if data:
                    st.session_state["photo_result"] = data
                    st.session_state["photo_sig"] = file_sig
                    st.session_state["photo_run_id"] = st.session_state.get("photo_run_id", 0) + 1

        if (
            "photo_result" in st.session_state
            and st.session_state.get("photo_sig") == file_sig
        ):
            data = st.session_state["photo_result"]
            detected = data.get("detected_ingredients") or []
            if detected:
                st.markdown("**Detected Ingredients:** " + ", ".join(map(str, detected)))
            render_recipe_cards(
                data.get("recipes", []),
                "missing_ingredients",
                f"photo_{st.session_state.get('photo_run_id', 0)}",
            )
            if show_raw_json:
                st.json(data)

with tab2:
    ingredients_text = st.text_area(
        "Available ingredients",
        placeholder="eggs, tomatoes, onions",
        height=90,
    )
    if st.button("Discover recipes", type="primary", key="btn_text", width="stretch"):
        if not ingredients_text.strip():
            st.warning("Please enter at least one ingredient.")
        else:
            prompt = (
                f"Given available ingredients: {ingredients_text}. "
                f"Suggest 3 cookable menus for {servings} servings. Return JSON with key recipes "
                "(list of objects with name, match_percentage, estimated_calories, extra_ingredients_needed, steps)."
            )
            with st.spinner("Finding menus..."):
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
        if st.session_state.get("text_result_source"):
            st.caption("Showing results for: " + st.session_state["text_result_source"])
        m1, m2, m3 = st.columns(3)
        m1.metric("Menus Found", len(recipes))
        cal_values = [to_number(r.get("estimated_calories"), -1) for r in recipes]
        valid_cals = [v for v in cal_values if v >= 0]
        avg_cal = round(sum(valid_cals) / len(valid_cals)) if valid_cals else 0
        m2.metric("Avg Calories", f"{avg_cal} kcal")
        m3.metric("Input Items", st.session_state.get("text_input_count", 0))

        render_recipe_cards(
            recipes,
            "extra_ingredients_needed",
            f"text_{st.session_state.get('text_run_id', 0)}",
        )
        if show_raw_json:
            st.json(data)

with tab3:
    menu_name = st.text_input("Dish name", placeholder="Chicken curry")
    if st.button("Create shopping list", type="primary", key="btn_menu", width="stretch"):
        if not menu_name.strip():
            st.warning("Please enter a dish name.")
        else:
            prompt = (
                f"For the dish '{menu_name}' ({servings} servings), return JSON with keys: "
                "menu_name, servings, estimated_calories_per_serving, "
                "ingredients (list of {item, quantity}), steps (list of strings)."
            )
            with st.spinner("Building shopping list..."):
                data = call_gemini_json(prompt)
            if data:
                st.session_state["menu_result"] = data
                st.session_state["menu_name_fallback"] = menu_name.strip()
                st.session_state["menu_run_id"] = st.session_state.get("menu_run_id", 0) + 1

    if "menu_result" in st.session_state:
        data = st.session_state["menu_result"]
        fallback_name = st.session_state.get("menu_name_fallback", "Recipe")
        run_id = st.session_state.get("menu_run_id", 0)

        st.subheader(data.get("menu_name", fallback_name))
        st.caption(
            f"Servings: {data.get('servings', servings)} | "
            f"~{data.get('estimated_calories_per_serving', 'N/A')} kcal / serving"
        )
        ingredients = data.get("ingredients") or []
        lines = []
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

        if lines:
            safe_filename = re.sub(r"[^a-z0-9]+", "_", fallback_name.lower()).strip("_") or "shopping"
            st.download_button(
                "⬇️ Download Shopping List (.md)",
                data="\n".join(lines),
                file_name=f"{safe_filename}_shopping_list.md",
                mime="text/markdown",
                width="stretch",
            )
            with st.expander("Copy list as text (useful on phones)"):
                st.code("\n".join(lines), language=None)

        steps = data.get("steps") or []
        if steps:
            st.markdown("**Cooking Steps**")
            for s_idx, step in enumerate(steps, start=1):
                st.write(f"{s_idx}. {step}")

        if show_raw_json:
            st.json(data)