"""English and Myanmar (Burmese) translations for Smart Kitchen AI."""

LANG_NAMES = {"en": "English", "my": "မြန်မာ"}

APP_TEXT = {
    "en": {
        # App bar & settings
        "lang_toggle": "မြန်မာ",
        "lang_toggle_help": "Switch to Myanmar (Burmese)",
        "brand_sub": "Kitchen Studio",
        "home": "Home",
        "settings": "Settings",
        "prefs_title": "Preferences",
        "gemini_connected": "Gemini connected",
        "gemini_missing_note": "Add a Gemini API key below to start cooking.",
        "model_label": "Model",
        "default_servings": "Default servings",
        "dev_json": "Developer JSON",
        "dev_json_help": "Show the raw Gemini response under each result.",
        "reset_workspace": "Reset workspace",
        "reset_help": "Clears generated results and the uploaded photo from this session.",
        "reset_note": "Reset only clears this browser session.",
        # Connect card
        "connect_title": "Connect Gemini to start cooking",
        "connect_text": (
            "This workspace needs a Google Gemini API key. Paste one below for this session — "
            "it stays in your browser session and is never stored on the server."
        ),
        "gemini_key_placeholder": "Paste your API key (starts with AIza...)",
        "get_key_link": "Get a free Gemini API key ↗",
        # Workspace intro
        "ws_eyebrow": "Kitchen studio",
        "ws_title": "What are we <em>cooking</em> today?",
        "ws_sub": (
            "Snap what&rsquo;s in your fridge, cook with what you already have, "
            "or plan a dish and let us write the shopping list."
        ),
        # Tabs
        "tab_scan": "Scan",
        "tab_recipes": "Recipes",
        "tab_shopping": "Shopping",
        # Scan tab
        "scan_title": "Snap your fridge",
        "scan_text": (
            "Upload a clear photo of your fridge, pantry or counter and we&rsquo;ll identify the ingredients inside."
        ),
        "scan_uploader_label": "Fridge or ingredient photo",
        "scan_tip1_title": "Bright &amp; clear",
        "scan_tip1_text": "Open the door fully",
        "scan_tip2_title": "Take your time",
        "scan_tip2_text": "Avoid blurry shots",
        "scan_tip3_title": "Show the shelves",
        "scan_tip3_text": "One or all of them",
        "err_image": "Could not read that image. Please upload a JPG, PNG, or WebP photo.",
        "ready_title": "Ready to scan",
        "ready_sub": "Review your photo, then analyze",
        "fridge_photo_label": "Fridge photo",
        "fridge_photo_text": (
            "We&rsquo;ll detect the visible ingredients and suggest recipes you can cook with what you have. "
            "Nothing is stored after your session ends."
        ),
        "analyze_photo": "Analyze photo",
        "spinner_scan": "Reading your fridge...",
        "scan_complete": "Scan complete",
        "scan_results_title": "Here&rsquo;s what we found",
        "detected_ingredients": "Detected ingredients",
        "recipes_you_can_make": "Recipes you can make",
        "based_on_scan": "Based on your scan",
        "recipes_empty": "No recipes were returned. Try adding a few more ingredients and try again.",
        "ingredients_to_add": "Ingredients to add",
        "extra_items_needed": "Extra items needed",
        "have_everything": "You already have everything you need",
        "how_to_make": "How to make it",
        "no_steps": "No cooking steps were returned for this recipe.",
        "raw_json": "Raw JSON response",
        # Recipes tab
        "recipes_title": "What&rsquo;s in your kitchen?",
        "recipes_text": (
            "List the ingredients you have on hand and we&rsquo;ll suggest three cookable menus "
            "for {servings} servings, flagging anything you&rsquo;re missing."
        ),
        "ingredients_placeholder": "e.g. eggs, tomatoes, onion, spinach, feta",
        "find_recipes": "Find recipes",
        "enter_ingredient": "Please enter at least one ingredient.",
        "spinner_recipes": "Finding recipes that fit...",
        "menu_ideas": "Menu ideas",
        "recipes_results_title": "Ways to use what you have",
        "stat_menus": "Menus found",
        "stat_avg_cal": "Avg calories",
        "stat_input": "Input items",
        "based_on": "Based on:",
        # Shopping tab
        "shopping_title": "Plan a dish",
        "shopping_text": (
            "Name any dish and we&rsquo;ll build a shopping list with quantities and clear cooking steps "
            "for {servings} servings."
        ),
        "dish_placeholder": "e.g. Chicken curry, vegetable stir-fry, pancakes",
        "create_list": "Create shopping list",
        "enter_dish": "Please enter a dish name.",
        "spinner_shopping": "Building your shopping list...",
        "shop_eyebrow": "Shopping list &amp; recipe",
        "servings_pill": "🍽 {count} servings",
        "kcal_serving": "🔥 ~{calories} kcal / serving",
        "ingredients_label": "Ingredients",
        "no_ingredients": "No ingredients were returned for this dish.",
        "download_list": "Download shopping list",
        "copy_expander": "Copy list as text (great for phones)",
        "copy_caption": "Use the copy button on the list below, then paste into your notes app.",
        "how_to_cook": "How to cook it",
        # Voice input
        "voice_recipes_label": "Speak your ingredients (Myanmar or English)",
        "voice_recipes_hint": "Tap the mic and list your ingredients — we&rsquo;ll turn your voice into text.",
        "voice_dish_label": "Speak the dish name (Myanmar or English)",
        "voice_dish_hint": "Tap the mic and say a dish name — we&rsquo;ll turn your voice into text.",
        "voice_processing": "Listening to your voice...",
        "voice_filled_recipes": "Voice added to the text box — edit it if needed.",
        "voice_filled_dish": "Voice added to the dish box — edit it if needed.",
        "voice_failed": "Could not understand the audio. Please try again.",
        # Shared labels & messages
        "match_pill": "🎯 {pct}% match",
        "cook_min": "⏱ {mins} min",
        "results_lang_note": "These results were generated in {old}. Run the request again to see them in {new}.",
        "err_location": (
            "Gemini API is not available from this network location. "
            "Use the deployed Streamlit app or a supported region."
        ),
        "err_generic": "Could not generate a structured response:",
        "err_voice_generic": "Could not transcribe the audio:",
    },
    "my": {
        # App bar & settings
        "lang_toggle": "English",
        "lang_toggle_help": "အင်္ဂလိပ်ဘာသာသို့ ပြောင်းပါ",
        "brand_sub": "မီးဖိုချောင် စတူဒီယို",
        "home": "ပင်မ",
        "settings": "ဆက်တင်",
        "prefs_title": "နှစ်သက်ရာ ရွေးချယ်မှုများ",
        "gemini_connected": "Gemini ချိတ်ဆက်ပြီးပါပြီ",
        "gemini_missing_note": "စတင်ချက်ပြုတ်ရန် အောက်တွင် Gemini API key ထည့်ပါ။",
        "model_label": "မော်ဒယ်",
        "default_servings": "ပုံမှန် ယောက်စာ",
        "dev_json": "Developer JSON",
        "dev_json_help": "ရလဒ်တစ်ခုစီအောက်တွင် Gemini ၏ မူလ JSON တုံ့ပြန်ချက်ကို ပြပါ။",
        "reset_workspace": "အလုပ်ခွင်ကို ပြန်လည်သတ်မှတ်ပါ",
        "reset_help": "ဤ session ရှိ ထုတ်ပေးထားသော ရလဒ်များနှင့် တင်ထားသော ဓာတ်ပုံကို ရှင်းလင်းပေးသည်။",
        "reset_note": "ပြန်လည်သတ်မှတ်ခြင်းသည် ဤဘရောက်ဇာ session ကိုသာ ရှင်းလင်းသည်။",
        # Connect card
        "connect_title": "စတင်ချက်ပြုတ်ရန် Gemini ကို ချိတ်ဆက်ပါ",
        "connect_text": (
            "ဤအလုပ်ခွင်သည် Google Gemini API key လိုအပ်သည်။ ဤ session အတွက် အောက်တွင် ကူးထည့်ပါ — "
            "၎င်းသည် သင့်ဘရောက်ဇာ session တွင်သာ ရှိပြီး ဆာဗာတွင် ဘယ်တော့မှ သိမ်းဆည်းမည်မဟုတ်ပါ။"
        ),
        "gemini_key_placeholder": "သင့် API key ကို ကူးထည့်ပါ (AIza... ဖြင့် စသည်)",
        "get_key_link": "အခမဲ့ Gemini API key ရယူပါ ↗",
        # Workspace intro
        "ws_eyebrow": "မီးဖိုချောင် စတူဒီယို",
        "ws_title": "ဒီနေ့ ဘာတွေ <em>ချက်ပြုတ်</em> ကြမလဲ?",
        "ws_sub": (
            "ရေခဲသေတ္တာထဲက ပစ္စည်းတွေကို ဓာတ်ပုံရိုက်ပါ၊ ရှိပြီးသားနဲ့ ချက်ပြုတ်ပါ၊ "
            "ဒါမှမဟုတ် ဟင်းတစ်ခုကို စီစဉ်ပြီး ဈေးဝယ်စာရင်းကို ကျွန်ုပ်တို့ ရေးပေးပါစေ။"
        ),
        # Tabs
        "tab_scan": "စကင်ဖတ်ပါ",
        "tab_recipes": "ချက်နည်း",
        "tab_shopping": "ဈေးဝယ်",
        # Scan tab
        "scan_title": "သင့်ရေခဲသေတ္တာကို ဓာတ်ပုံရိုက်ပါ",
        "scan_text": (
            "ရေခဲသေတ္တာ၊ စားနပ်ရိက္ခာသိုလှောင်စရာ သို့မဟုတ် စင်ပေါ်ရှိ ပစ္စည်းများ၏ "
            "ရှင်းလင်းသော ဓာတ်ပုံတင်ပါ၊ အတွင်းရှိ ပါဝင်ပစ္စည်းများကို ကျွန်ုပ်တို့ ဖော်ထုတ်ပေးပါမည်။"
        ),
        "scan_uploader_label": "ရေခဲသေတ္တာ သို့မဟုတ် ပါဝင်ပစ္စည်း ဓာတ်ပုံ",
        "scan_tip1_title": "တောက်ပပြီး ရှင်းလင်းစွာ",
        "scan_tip1_text": "တံခါးကို အပြည့်ဖွင့်ပါ",
        "scan_tip2_title": "အလောတကြီး မရိုက်ပါနှင့်",
        "scan_tip2_text": "ဝါးနေသော ပုံများကို ရှောင်ပါ",
        "scan_tip3_title": "စင်များကို ပြပါ",
        "scan_tip3_text": "တစ်ခုခု သို့မဟုတ် အားလုံး",
        "err_image": "ထိုပုံကို ဖတ်၍မရပါ။ JPG၊ PNG သို့မဟုတ် WebP ဓာတ်ပုံကို တင်ပါ။",
        "ready_title": "စကင်ဖတ်ရန် အသင့်ဖြစ်ပါပြီ",
        "ready_sub": "ဓာတ်ပုံကို စစ်ဆေးပြီး စစ်ဆေးမှု စတင်ပါ",
        "fridge_photo_label": "ရေခဲသေတ္တာ ဓာတ်ပုံ",
        "fridge_photo_text": (
            "မြင်နိုင်သော ပါဝင်ပစ္စည်းများကို ဖော်ထုတ်ပြီး သင်ရှိပြီးသားပစ္စည်းများနဲ့ "
            "ချက်နိုင်သော ချက်ပြုတ်နည်းများကို အကြံပြုပေးပါမည်။ သင့် session ပြီးဆုံးပြီးနောက် ဘာမှ မသိမ်းဆည်းပါ။"
        ),
        "analyze_photo": "ဓာတ်ပုံကို စစ်ဆေးပါ",
        "spinner_scan": "သင့်ရေခဲသေတ္တာကို ဖတ်နေပါသည်...",
        "scan_complete": "စကင်ဖတ်ပြီးပါပြီ",
        "scan_results_title": "ကျွန်ုပ်တို့ တွေ့ရှိသည်များ",
        "detected_ingredients": "တွေ့ရှိသော ပါဝင်ပစ္စည်းများ",
        "recipes_you_can_make": "ချက်လုပ်နိုင်သော ချက်ပြုတ်နည်းများ",
        "based_on_scan": "သင့်စကင်ဖတ်မှုအပေါ် အခြေခံသည်",
        "recipes_empty": "ချက်ပြုတ်နည်း မရှိပါ။ ပါဝင်ပစ္စည်း အနည်းငယ် ထပ်ထည့်ပြီး ထပ်စမ်းကြည့်ပါ။",
        "ingredients_to_add": "ထည့်ရန် ပါဝင်ပစ္စည်းများ",
        "extra_items_needed": "လိုအပ်သော အပိုပစ္စည်းများ",
        "have_everything": "လိုအပ်သမျှ သင့်မှာ အပြည့်အဝ ရှိပြီးသားပါ",
        "how_to_make": "ချက်ပြုတ်နည်း",
        "no_steps": "ဤချက်ပြုတ်နည်းအတွက် အဆင့်များ မပါလာပါ။",
        "raw_json": "မူလ JSON တုံ့ပြန်ချက်",
        # Recipes tab
        "recipes_title": "သင့်မီးဖိုချောင်ထဲမှာ ဘာတွေ ရှိလဲ?",
        "recipes_text": (
            "လက်ထဲရှိ ပါဝင်ပစ္စည်းများကို စာရင်းပြုလုပ်ပါ၊ {servings} ယောက်စာအတွက် "
            "ချက်နိုင်သော မီနူး သုံးခုကို အကြံပြုပေးပါမည်၊ လိုနေသေးသည်များကိုလည်း ဖော်ပြပေးပါမည်။"
        ),
        "ingredients_placeholder": "ဥပမာ — ကြက်ဥ၊ ခရမ်းချင်း၊ ကြက်သွန်၊ ဟင်းနုနွယ်ရွက်၊ ဒိန်ခဲ",
        "find_recipes": "ချက်ပြုတ်နည်းများ ရှာပါ",
        "enter_ingredient": "ပါဝင်ပစ္စည်း အနည်းဆုံး တစ်မျိုး ထည့်ပါ။",
        "spinner_recipes": "ကိုက်ညီသော ချက်ပြုတ်နည်းများ ရှာနေပါသည်...",
        "menu_ideas": "မီနူး အကြံပြုချက်များ",
        "recipes_results_title": "ရှိပြီးသားပစ္စည်းများဖြင့် ချက်လုပ်နည်းများ",
        "stat_menus": "တွေ့ရှိသော မီနူးများ",
        "stat_avg_cal": "ပျမ်းမျှ ကယ်လိုရီ",
        "stat_input": "ထည့်ထားသော ပစ္စည်းများ",
        "based_on": "အခြေခံသည် —",
        # Shopping tab
        "shopping_title": "ဟင်းတစ်ခွက် စီစဉ်ပါ",
        "shopping_text": (
            "ဟင်းနာမည်တစ်ခုခုကို ရေးပါ၊ {servings} ယောက်စာအတွက် ပမာဏများနှင့်အတူ "
            "ဈေးဝယ်စာရင်းနှင့် ရှင်းလင်းသော ချက်ပြုတ်နည်းများကို ပြုလုပ်ပေးပါမည်။"
        ),
        "dish_placeholder": "ဥပမာ — ကြက်သားဟင်း၊ ဟင်းသီးဟင်းရွက်ကြော်၊ ပန်ကိတ်",
        "create_list": "ဈေးဝယ်စာရင်း ပြုလုပ်ပါ",
        "enter_dish": "ဟင်းနာမည် ထည့်ပါ။",
        "spinner_shopping": "ဈေးဝယ်စာရင်း ပြုလုပ်နေပါသည်...",
        "shop_eyebrow": "ဈေးဝယ်စာရင်း နှင့် ချက်ပြုတ်နည်း",
        "servings_pill": "🍽 {count} ယောက်စာ",
        "kcal_serving": "🔥 ~{calories} kcal / တစ်ယောက်စာ",
        "ingredients_label": "ပါဝင်ပစ္စည်းများ",
        "no_ingredients": "ဤဟင်းအတွက် ပါဝင်ပစ္စည်းများ မပါလာပါ။",
        "download_list": "ဈေးဝယ်စာရင်း ဒေါင်းလုဒ်လုပ်ပါ",
        "copy_expander": "စာသားအနေဖြင့် ကူးယူပါ (ဖုန်းအတွက် အဆင်ပြေသည်)",
        "copy_caption": "အောက်စာရင်း၏ ကူးယူခလုတ်ကို အသုံးပြုပြီး သင့် notes အက်ပ်ထဲ ကူးထည့်ပါ။",
        "how_to_cook": "ချက်ပြုတ်နည်း",
        # Voice input
        "voice_recipes_label": "ပါဝင်ပစ္စည်းများကို အသံဖြင့် ပြောပါ (မြန်မာ သို့မဟုတ် အင်္ဂလိပ်)",
        "voice_recipes_hint": "မိုက်ခလုတ်ကို နှိပ်ပြီး သင့်မှာရှိတဲ့ ပစ္စည်းတွေကို ပြောပါ — အသံကို စာသားအဖြစ် ပြောင်းပေးပါမယ်။",
        "voice_dish_label": "ဟင်းနာမည်ကို အသံဖြင့် ပြောပါ (မြန်မာ သို့မဟုတ် အင်္ဂလိပ်)",
        "voice_dish_hint": "မိုက်ခလုတ်ကို နှိပ်ပြီး ဟင်းနာမည်ကို ပြောပါ — အသံကို စာသားအဖြစ် ပြောင်းပေးပါမယ်။",
        "voice_processing": "သင့်အသံကို နားထောင်နေပါသည်...",
        "voice_filled_recipes": "အသံမှ ရရှိသော စာသားကို အပေါ်ဘက်စာရိုက်ကွက်ထဲ ထည့်ပေးပြီးပါပြီ — လိုအပ်သလို ပြင်ဆင်ပါ။",
        "voice_filled_dish": "အသံမှ ရရှိသော ဟင်းနာမည်ကို အပေါ်ဘက်ကွက်ထဲ ထည့်ပေးပြီးပါပြီ — လိုအပ်သလို ပြင်ဆင်ပါ။",
        "voice_failed": "အသံကို နားလည်နိုင်ခြင်း မရှိပါ။ ထပ်ကြိုးစားပါ။",
        # Shared labels & messages
        "match_pill": "🎯 {pct}% ကိုက်ညီ",
        "cook_min": "⏱ {mins} မိနစ်",
        "results_lang_note": "ဤရလဒ်များကို {old} ဖြင့် ထုတ်ပေးထားသည်။ {new} ဖြင့် ကြည့်လိုပါက ထပ်မံစစ်ဆေးပါ။",
        "err_location": (
            "ဤကွန်ရက်တည်နေရာမှ Gemini API ကို အသုံးပြု၍မရပါ။ "
            "တင်ထားသော Streamlit အက်ပ် သို့မဟုတ် ပံ့ပိုးထားသော ဒေသမှ စမ်းကြည့်ပါ။"
        ),
        "err_generic": "ဖွဲ့စည်းထားသော တုံ့ပြန်ချက် ထုတ်ပေး၍မရပါ —",
        "err_voice_generic": "အသံကို စာသားအဖြစ် ပြောင်း၍မရပါ —",
    },
}


LANDING_TEXT = {
    "en": {
        "open_app": "Open app",
        "nav_features": "Features",
        "nav_how": "How it works",
        "nav_screens": "Phone &amp; desktop",
        "nav_faq": "FAQ",
        "hero_pill": "Your AI sous-chef for everyday cooking",
        "hero_title": (
            'Cook something <em>delicious</em> with what you <span class="underline">already have.</span>'
        ),
        "hero_sub": (
            "Snap a photo of your fridge or type the ingredients on hand — Smart Kitchen AI finds recipes "
            "you can cook right now, then builds your shopping list."
        ),
        "hero_meta_try": "Free to try",
        "hero_meta_account": "No account needed",
        "hero_meta_devices": "Phone &amp; desktop",
        "hero_meta_how": "See how it works",
        "stage_scan_eyebrow": "Fridge scan",
        "stage_scan_title": "5 ingredients found",
        "stage_chips": ["🥚 Eggs", "🍅 Tomatoes", "🧅 Onion", "🧀 Feta", "🥬 Spinach"],
        "stage_best_match": "Best match",
        "stage_match_pill": "92% match",
        "stage_recipe_title": "Tomato &amp; spinach frittata",
        "stage_meta_time": "⏱ 20 min",
        "stage_meta_kcal": "🔥 380 kcal",
        "stage_meta_servings": "🍽 2 servings",
        "stage_steps": "3 easy steps",
        "stage_list_title": "Shopping list",
        "stage_list_items": [("Eggs", True), ("Tomatoes", True), ("Fresh spinach", False), ("Feta cheese", False)],
        "stage_powered": "Powered by Gemini",
        "features_eyebrow": "What it does",
        "features_title": "One kitchen assistant, three superpowers.",
        "features_sub": (
            "Everything you need to turn random fridge contents into a real meal — without endless scrolling "
            "or another grocery run."
        ),
        "feature1_title": "Snap your fridge",
        "feature1_text": (
            "Upload a photo of your fridge or pantry and we&rsquo;ll spot the ingredients you already have — "
            "no typing required."
        ),
        "feature1_chips": ["🥚 Eggs", "🍅 Tomatoes", "🥬 Spinach"],
        "feature1_drop": "📷 Drop a fridge photo here",
        "feature2_title": "Find recipes that fit",
        "feature2_text": (
            "Type what&rsquo;s on hand or let the photo do the talking. Get three cookable menus ranked by "
            "how well they match your kitchen."
        ),
        "feature2_visual_title": "🍳 Tomato &amp; spinach frittata",
        "feature2_visual_match": "92% match",
        "feature2_visual_meta": "⏱ 20 min &nbsp;·&nbsp; 🔥 380 kcal",
        "feature2_visual_steps": "3 easy steps",
        "feature3_title": "Build a shopping list",
        "feature3_text": (
            "Pick any dish and get a tidy checklist of ingredients with quantities, plus clear cooking steps. "
            "Copy it to your notes or download it."
        ),
        "feature3_rows": [
            ("Eggs", "4", True),
            ("Tomatoes", "3", True),
            ("Fresh spinach", "1 bag", False),
            ("Feta cheese", "100 g", False),
        ],
        "how_eyebrow": "How it works",
        "how_title": "From fridge to dinner in three easy steps.",
        "how_sub": (
            "No setup, no complicated filters. Just tell Smart Kitchen what you have and let it do the thinking."
        ),
        "how1_title": "Snap it or type it",
        "how1_text": "Photograph your fridge or pantry, or simply type the ingredients you have on hand.",
        "how2_title": "Pick your best match",
        "how2_text": (
            "Get three cookable recipes ranked by how well they match what&rsquo;s already in your kitchen."
        ),
        "how3_title": "Shop and start cooking",
        "how3_text": (
            "Turn any dish into a tidy ingredient checklist with quantities, then tick items off as you go."
        ),
        "promise_eyebrow": "Why you&rsquo;ll love it",
        "promise_title": "Less food wasted.<br>Less guesswork at 6 p.m.",
        "promise_items": [
            "Recipes built around what you already own",
            "Missing ingredients clearly flagged before you start",
            "A shopping list you can tick off in the store",
            "One experience that feels right on phone and desktop",
        ],
        "promise_foot": "Powered by Google Gemini &nbsp;·&nbsp; Works in any modern browser",
        "screens_eyebrow": "Phone + desktop",
        "screens_title": "Beautiful on the big screen. Effortless on the small one.",
        "screens_text": (
            "The same smart kitchen, tuned for wherever you are cooking. On phones, the workspace becomes a "
            "thumb-friendly switcher with full-width buttons and neatly stacked cards. On desktop, everything "
            "breathes with a spacious, focused layout."
        ),
        "screens_points": [
            "Thumb-friendly tabs &amp; buttons",
            "Cards that stack on any screen",
            "Copy your list for notes apps",
            "Installable Android app",
        ],
        "mock_scan": "Scan",
        "mock_recipes": "Recipes",
        "mock_shopping": "Shopping",
        "mock_analyze": "Analyze photo",
        "mock_menus": "3 menus",
        "faq_eyebrow": "Good to know",
        "faq_title": "Questions, answered.",
        "faq_items": [
            (
                "Do I need an account to use it?",
                "No. Open the app and you&rsquo;re cooking. There&rsquo;s nothing to sign up for and nothing to "
                "download — though an Android APK is available if you prefer an app icon on your home screen.",
            ),
            (
                "Do I need my own Gemini API key?",
                "The hosted version uses the site&rsquo;s own Gemini connection. If you run Smart Kitchen AI "
                "yourself, add your Gemini API key to <code>.env</code> or Streamlit Secrets, or paste it under "
                "Settings in the app.",
            ),
            (
                "How accurate are the recipes and calorie estimates?",
                "Recipes and calorie estimates are AI-generated suggestions meant to inspire you. Always "
                "double-check allergens, raw-meat and seafood safety, and any dietary restrictions before cooking.",
            ),
            (
                "Can I use it on my phone?",
                "Yes. Use the web app in any phone browser or install the Smart Kitchen AI Android app. The "
                "layout switches to full-width buttons, scrollable tabs and stacked cards so everything is easy to tap.",
            ),
            (
                "Where can I get a free Gemini API key?",
                'Visit <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">Google AI '
                "Studio</a>, create a key, and paste it into Settings if the app asks for one.",
            ),
        ],
        "cta_eyebrow": "Ready when you are",
        "cta_title": "Hungry? Let&rsquo;s see what you can make.",
        "cta_sub": "Open the kitchen, show us what&rsquo;s in the fridge, and get dinner ideas in seconds.",
        "cta_button": "Open the kitchen",
        "footer_note": (
            "AI recipe suggestions can be imperfect — always check allergens, freshness and food safety before cooking."
        ),
    },
    "my": {
        "open_app": "ဖွင့်ပါ",
        "nav_features": "အင်္ဂါရပ်များ",
        "nav_how": "ဘယ်လိုအလုပ်လုပ်လဲ",
        "nav_screens": "ဖုန်းနှင့် ကွန်ပျူတာ",
        "nav_faq": "မေးလေ့ရှိသော မေးခွန်းများ",
        "hero_pill": "နေ့စဉ်ချက်ပြုတ်ရာအတွက် သင့် AI လက်ထောက်",
        "hero_title": (
            'သင့်မှာ <span class="underline">ရှိပြီးသား</span> ပစ္စည်းတွေနဲ့ '
            '<em>အရသာရှိတဲ့</em> ဟင်းတစ်ခွက် ချက်ပြုတ်လိုက်ပါ။'
        ),
        "hero_sub": (
            "သင့်ရေခဲသေတ္တာကို ဓာတ်ပုံရိုက်ပါ သို့မဟုတ် လက်ထဲရှိ ပစ္စည်းစာရင်းကို ရိုက်ထည့်ပါ — "
            "Smart Kitchen AI က အခုချက်ချင်း ချက်နိုင်တဲ့ ချက်ပြုတ်နည်းတွေကို ရှာပေးပြီး "
            "ဈေးဝယ်စာရင်းပါ ပြုလုပ်ပေးပါမယ်။"
        ),
        "hero_meta_try": "အခမဲ့ စမ်းသုံးနိုင်သည်",
        "hero_meta_account": "အကောင့် မလိုအပ်ပါ",
        "hero_meta_devices": "ဖုန်းနှင့် ကွန်ပျူတာ",
        "hero_meta_how": "ဘယ်လိုအလုပ်လုပ်လဲ ကြည့်ပါ",
        "stage_scan_eyebrow": "ရေခဲသေတ္တာ စကင်ဖတ်ခြင်း",
        "stage_scan_title": "ပစ္စည်း ၅ မျိုး တွေ့ရှိသည်",
        "stage_chips": ["🥚 ကြက်ဥ", "🍅 ခရမ်းချင်း", "🧅 ကြက်သွန်", "🧀 ဒိန်ခဲ", "🥬 ဟင်းနုနွယ်ရွက်"],
        "stage_best_match": "အကောင်းဆုံး ကိုက်ညီမှု",
        "stage_match_pill": "92% ကိုက်ညီ",
        "stage_recipe_title": "ခရမ်းချင်းနှင့် ဟင်းနုနွယ်ရွက် ကြက်ဥမွှေ",
        "stage_meta_time": "⏱ 20 မိနစ်",
        "stage_meta_kcal": "🔥 380 kcal",
        "stage_meta_servings": "🍽 2 ယောက်စာ",
        "stage_steps": "လွယ်ကူသော အဆင့် 3 ဆင့်",
        "stage_list_title": "ဈေးဝယ်စာရင်း",
        "stage_list_items": [
            ("ကြက်ဥ", True),
            ("ခရမ်းချင်း", True),
            ("ဟင်းနုနွယ်ရွက် လတ်လတ်ဆတ်ဆတ်", False),
            ("ဒိန်ခဲ", False),
        ],
        "stage_powered": "Gemini ဖြင့် မောင်းနှင်သည်",
        "features_eyebrow": "ဘာလုပ်ပေးနိုင်လဲ",
        "features_title": "မီးဖိုချောင်အကူတစ်ခုတည်းနဲ့ စွမ်းရည်သုံးမျိုး။",
        "features_sub": (
            "ရေခဲသေတ္တာထဲက ရှိသမျှပစ္စည်းတွေကို စစ်မှန်တဲ့ဟင်းတစ်ခွက်ဖြစ်အောင် ပြောင်းလဲဖို့ "
            "လိုအပ်သမျှ ဒီမှာရှိပါတယ် — စာမျက်နှာတွေ အဆက်မပြတ် လှန်စရာမလို၊ ဈေးထပ်သွားစရာလည်း မလိုပါဘူး။"
        ),
        "feature1_title": "ရေခဲသေတ္တာကို ဓာတ်ပုံရိုက်ပါ",
        "feature1_text": (
            "ရေခဲသေတ္တာ သို့မဟုတ် စားနပ်ရိက္ခာသိုလှောင်စရာရဲ့ ဓာတ်ပုံကို တင်ပါ၊ "
            "သင်မှာရှိပြီးသား ပစ္စည်းတွေကို ကျွန်ုပ်တို့ ရှာဖွေပေးပါမယ် — စာရိုက်ထည့်ဖို့ မလိုပါ။"
        ),
        "feature1_chips": ["🥚 ကြက်ဥ", "🍅 ခရမ်းချင်း", "🥬 ဟင်းနုနွယ်ရွက်"],
        "feature1_drop": "📷 ရေခဲသေတ္တာဓာတ်ပုံကို ဒီမှာ ထည့်ပါ",
        "feature2_title": "သင့်နဲ့ကိုက်ညီတဲ့ ချက်ပြုတ်နည်းများ ရှာပါ",
        "feature2_text": (
            "လက်ထဲရှိတာတွေကို ရိုက်ထည့်ပါ၊ ဒါမှမဟုတ် ဓာတ်ပုံကိုပဲ ပြောခိုင်းလိုက်ပါ။ "
            "သင့်မီးဖိုချောင်နဲ့ ကိုက်ညီမှုအလိုက် စီထားတဲ့ ချက်နိုင်တဲ့ မီနူး သုံးခု ရပါမယ်။"
        ),
        "feature2_visual_title": "🍳 ခရမ်းချင်းနှင့် ဟင်းနုနွယ်ရွက် ကြက်ဥမွှေ",
        "feature2_visual_match": "92% ကိုက်ညီ",
        "feature2_visual_meta": "⏱ 20 မိနစ် &nbsp;·&nbsp; 🔥 380 kcal",
        "feature2_visual_steps": "လွယ်ကူသော အဆင့် 3 ဆင့်",
        "feature3_title": "ဈေးဝယ်စာရင်း ပြုလုပ်ပါ",
        "feature3_text": (
            "ကြိုက်တဲ့ဟင်းတစ်ခွက်ကို ရွေးပါ၊ ပမာဏပါတဲ့ ပါဝင်ပစ္စည်းစာရင်းနဲ့ ရှင်းလင်းတဲ့ ချက်ပြုတ်နည်းတွေ "
            "ရပါမယ်။ သင့် notes ထဲ ကူးထည့်ပါ သို့မဟုတ် ဒေါင်းလုဒ်လုပ်ပါ။"
        ),
        "feature3_rows": [
            ("ကြက်ဥ", "4", True),
            ("ခရမ်းချင်း", "3", True),
            ("ဟင်းနုနွယ်ရွက် လတ်လတ်ဆတ်ဆတ်", "1 ထုပ်", False),
            ("ဒိန်ခဲ", "100 g", False),
        ],
        "how_eyebrow": "ဘယ်လိုအလုပ်လုပ်လဲ",
        "how_title": "ရေခဲသေတ္တာကနေ ညစာအထိ လွယ်ကူတဲ့ အဆင့်သုံးဆင့်နဲ့။",
        "how_sub": (
            "ပြင်ဆင်စရာမလို၊ ရှုပ်ထွေးတဲ့ စစ်ထုတ်ချက်တွေလည်း မလို။ "
            "သင့်မှာရှိတာကို Smart Kitchen ကိုပြောလိုက်ပါ၊ ကျန်တာကို သူက တွေးပေးပါမယ်။"
        ),
        "how1_title": "ဓာတ်ပုံရိုက်ပါ သို့မဟုတ် စာရိုက်ပါ",
        "how1_text": "ရေခဲသေတ္တာ သို့မဟုတ် စားနပ်ရိက္ခာသိုလှောင်စရာကို ဓာတ်ပုံရိုက်ပါ၊ ဒါမှမဟုတ် လက်ထဲရှိပစ္စည်းတွေကို ရိုက်ထည့်ပါ။",
        "how2_title": "အကောင်းဆုံး ကိုက်ညီမှုကို ရွေးပါ",
        "how2_text": "သင့်မီးဖိုချောင်ထဲမှာ ရှိပြီးသားတွေနဲ့ ကိုက်ညီမှုအလိုက် စီထားတဲ့ ချက်နိုင်တဲ့ ချက်ပြုတ်နည်း သုံးခု ရပါမယ်။",
        "how3_title": "ဈေးဝယ်ပြီး ချက်ပြုတ်စတင်ပါ",
        "how3_text": "မည်သည့်ဟင်းကိုမဆို အသေးစိတ်ပါဝင်ပစ္စည်းစာရင်းနဲ့ ပမာဏပါ ပြုလုပ်ပေးပြီး ဝယ်ပြီးတာနဲ့ အမှန်ခြစ်သွားနိုင်ပါတယ်။",
        "promise_eyebrow": "ဘာကြောင့် နှစ်သက်ရမလဲ",
        "promise_title": "အစားအစာ အလွမ်းခံရတာ လျော့နည်း။<br>ညနေ ၆ နာရီမှာ ဘာချက်ရမလဲ စဉ်းစားရတာ လျော့နည်း။",
        "promise_items": [
            "သင်ပိုင်ဆိုင်ပြီးသား ပစ္စည်းတွေကို အခြေခံတဲ့ ချက်ပြုတ်နည်းများ",
            "မစတင်ခင် လိုနေသေးတဲ့ ပစ္စည်းများကို ရှင်းရှင်းလင်းလင်း ဖော်ပြထားသည်",
            "ဈေးဆိုင်မှာ အမှန်ခြစ်သွားနိုင်တဲ့ ဈေးဝယ်စာရင်း",
            "ဖုန်းနဲ့ ကွန်ပျူတာ နှစ်မျိုးလုံးမှာ သက်တောင့်သက်သာ အသုံးပြုနိုင်တဲ့ အတွေ့အကြုံတစ်ခုတည်း",
        ],
        "promise_foot": "Google Gemini ဖြင့် မောင်းနှင်သည် &nbsp;·&nbsp; ခေတ်မီဘရောက်ဇာများတွင် အလုပ်လုပ်သည်",
        "screens_eyebrow": "ဖုန်း + ကွန်ပျူတာ",
        "screens_title": "ကြီးမားတဲ့ မျက်နှာပြင်မှာ လှပသည်။ သေးငယ်တဲ့ မျက်နှာပြင်မှာ လွယ်ကူသည်။",
        "screens_text": (
            "တူညီတဲ့ မီးဖိုချောင်စနစ်ကို သင်ချက်ပြုတ်နေတဲ့ နေရာမရွေး အံကိုက်ဖြစ်အောင် ပြင်ဆင်ထားပါတယ်။ "
            "ဖုန်းပေါ်မှာ လက်မနဲ့ အလွယ်တကူ နှိပ်နိုင်တဲ့ အကန့်အလှည့်စနစ်၊ အပြည့်အကျယ်ခလုတ်များနဲ့ စနစ်တကျ စီထားတဲ့ ကတ်များ ဖြစ်လာပါတယ်။ "
            "ကွန်ပျူတာပေါ်မှာတော့ ကျယ်ဝန်းပြီး အာရုံစူးစိုက်နိုင်တဲ့ အပြင်အဆင်နဲ့ အသက်ဝင်လှပါတယ်။"
        ),
        "screens_points": [
            "လက်မနဲ့ အဆင်ပြေသော တက်ဘ်နှင့် ခလုတ်များ",
            "မည်သည့်မျက်နှာပြင်တွင်မဆို စီကျသော ကတ်များ",
            "notes အက်ပ်အတွက် စာရင်းကူးယူနိုင်ခြင်း",
            "ထည့်သွင်းနိုင်သော Android အက်ပ်",
        ],
        "mock_scan": "စကင်",
        "mock_recipes": "ချက်ပြုတ်နည်း",
        "mock_shopping": "ဈေးဝယ်",
        "mock_analyze": "ဓာတ်ပုံ စစ်ဆေးပါ",
        "mock_menus": "မီနူး 3 ခု",
        "faq_eyebrow": "သိထားသင့်သည်များ",
        "faq_title": "မေးခွန်းများနှင့် အဖြေများ။",
        "faq_items": [
            (
                "အသုံးပြုရန် အကောင့်လိုအပ်ပါသလား?",
                "မလိုအပ်ပါ။ အက်ပ်ကိုဖွင့်လိုက်ရုံနဲ့ ချက်ပြုတ်စတင်နိုင်ပါပြီ။ စာရင်းသွင်းရန် သို့မဟုတ် "
                "ဒေါင်းလုဒ်လုပ်ရန် ဘာမှမလိုပါ — ဒါပေမယ့် ဖုန်းမျက်နှာပြင်ပေါ်မှာ အက်ပ်အိုင်ကွန် လိုချင်ရင်တော့ "
                "Android APK ကို အသုံးပြုနိုင်ပါတယ်။",
            ),
            (
                "ကိုယ်ပိုင် Gemini API key လိုအပ်ပါသလား?",
                "အွန်လိုင်းတင်ထားသော ဗားရှင်းသည် ဆိုက်၏ ကိုယ်ပိုင် Gemini ချိတ်ဆက်မှုကို အသုံးပြုသည်။ "
                "Smart Kitchen AI ကို ကိုယ်တိုင်လည်ပတ်မည်ဆိုပါက Gemini API key ကို <code>.env</code> "
                "သို့မဟုတ် Streamlit Secrets တွင် ထည့်ပါ၊ သို့မဟုတ် အက်ပ်အတွင်းရှိ Settings တွင် ကူးထည့်ပါ။",
            ),
            (
                "ချက်ပြုတ်နည်းများနှင့် ကယ်လိုရီခန့်မှန်းချက်များ ဘယ်လောက်တိကျပါသလဲ?",
                "ချက်ပြုတ်နည်းများနှင့် ကယ်လိုရီခန့်မှန်းချက်များသည် AI မှ ထုတ်ပေးသော အကြံပြုချက်များသာ ဖြစ်ပါသည်။ "
                "မချက်ပြုတ်မီ ဓာတ်မတည့်မှုများ၊ အစိမ်းအမဲကြွက်နှင့် ပင်လယ်စာ ဘေးကင်းလုံခြုံမှု၊ "
                "အစားအစာ ကန့်သတ်ချက်များကို အမြဲတမ်း ပြန်လည်စစ်ဆေးပါ။",
            ),
            (
                "ဖုန်းပေါ်မှာ အသုံးပြုနိုင်ပါသလား?",
                "အသုံးပြုနိုင်ပါတယ်။ ဖုန်းဘရောက်ဇာတစ်ခုခုတွင် ဝဘ်အက်ပ်ကို အသုံးပြုပါ သို့မဟုတ် Smart Kitchen AI Android "
                "အက်ပ်ကို ထည့်သွင်းပါ။ အပြင်အဆင်သည် အပြည့်အကျယ်ခလုတ်များ၊ လှိမ့်ကြည့်နိုင်သော တက်ဘ်များနှင့် "
                "စီကျသောကတ်များအဖြစ် ပြောင်းလဲသွားပြီး အရာအားလုံးကို နှိပ်ရလွယ်ကူပါတယ်။",
            ),
            (
                "အခမဲ့ Gemini API key ကို ဘယ်မှာ ရနိုင်ပါသလဲ?",
                '<a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">Google AI Studio</a> '
                "ကို ဝင်ကြည့်ပါ၊ key တစ်ခု ဖန်တီးပြီး အက်ပ်က တောင်းဆိုပါက Settings ထဲတွင် ကူးထည့်ပါ။",
            ),
        ],
        "cta_eyebrow": "သင်အဆင်သင့်ဖြစ်တာနဲ့ စတင်နိုင်ပါပြီ",
        "cta_title": "ဗိုက်ဆာနေပြီလား? ဘာတွေချက်နိုင်လဲ ကြည့်လိုက်ရအောင်။",
        "cta_sub": "မီးဖိုချောင်ကိုဖွင့်ပါ၊ ရေခဲသေတ္တာထဲမှာ ဘာတွေရှိလဲ ပြပါ၊ စက္ကန့်ပိုင်းအတွင်း ညစာအကြံပြုချက်များ ရပါမယ်။",
        "cta_button": "မီးဖိုချောင်ကို ဖွင့်ပါ",
        "footer_note": (
            "AI မှ ထုတ်ပေးသော ချက်ပြုတ်နည်းအကြံပြုချက်များသည် အမြဲတမ်း ပြည့်စုံကောင်းမွန်မည်မဟုတ်ပါ — "
            "မချက်ပြုတ်မီ ဓာတ်မတည့်မှုများ၊ လတ်ဆတ်မှုနှင့် အစားအစာဘေးကင်းလုံခြုံမှုကို အမြဲစစ်ဆေးပါ။"
        ),
    },
}


def normalize_lang(lang) -> str:
    return "my" if str(lang).lower() in ("my", "mm", "burmese", "myanmar") else "en"


def get_lang() -> str:
    import streamlit as st

    if "lang" not in st.session_state:
        st.session_state["lang"] = "en"
    return normalize_lang(st.session_state.get("lang"))


def toggle_lang() -> None:
    import streamlit as st

    st.session_state["lang"] = "my" if get_lang() == "en" else "en"


def tr(key: str, **kwargs) -> str:
    """Return the UI string for the active language, with optional formatting."""
    lang = get_lang()
    template = APP_TEXT[lang].get(key) or APP_TEXT["en"].get(key, key)
    if kwargs:
        return template.format(**kwargs)
    return template


def landing_text(lang: str) -> dict:
    return LANDING_TEXT[normalize_lang(lang)]
