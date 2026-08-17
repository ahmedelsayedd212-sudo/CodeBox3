import colorsys
import streamlit as st


# ==================================================
# Page Configuration
# ==================================================

st.set_page_config(
    page_title="Home Color Advisor | CodeBox",
    page_icon="🏠",
    layout="wide",
)


# ==================================================
# CSS
# ==================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 45px;
        font-weight: 800;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 19px;
        opacity: 0.75;
        margin-bottom: 30px;
    }

    .color-card {
        border-radius: 16px;
        padding: 18px;
        border: 1px solid rgba(128,128,128,0.25);
        margin-bottom: 15px;
    }

    .color-preview {
        height: 120px;
        border-radius: 14px;
        margin-bottom: 12px;
        border: 1px solid rgba(128,128,128,0.3);
    }

    .color-name {
        font-size: 20px;
        font-weight: 700;
    }

    .hex-code {
        font-family: monospace;
        opacity: 0.8;
    }

    .best-box {
        padding: 20px;
        border-radius: 16px;
        border: 2px solid rgba(128,128,128,0.3);
        margin: 20px 0;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ==================================================
# Header
# ==================================================

st.markdown(
    '<div class="main-title">🏠 Home Color Advisor</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">'
    'اختار لون في بيتك وأنا أقترح لك ألوان متناسقة معه 🎨'
    '</div>',
    unsafe_allow_html=True,
)

st.divider()


# ==================================================
# Room Type
# ==================================================

st.write("### 🏠 1. اختار المكان")

room = st.selectbox(
    "نوع المكان",
    [
        "🛏️ غرفة نوم",
        "🛋️ غرفة معيشة",
        "🍽️ غرفة سفرة",
        "🍳 مطبخ",
        "🚿 حمام",
        "🚪 مدخل",
        "🏠 مكان عام",
    ],
)


# ==================================================
# Color Picker
# ==================================================

st.write("### 🎨 2. اختار اللون الموجود عندك")

base_color = st.color_picker(
    "لون الحائط / الأثاث / العنصر الأساسي",
    "#D8C3A5",
)


# ==================================================
# Color Functions
# ==================================================

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")

    return (
        int(hex_color[0:2], 16),
        int(hex_color[2:4], 16),
        int(hex_color[4:6], 16),
    )


def rgb_to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(
        *rgb
    )


def mix_colors(color1, color2, ratio=0.5):

    r1, g1, b1 = hex_to_rgb(color1)
    r2, g2, b2 = hex_to_rgb(color2)

    r = round(r1 * (1 - ratio) + r2 * ratio)
    g = round(g1 * (1 - ratio) + g2 * ratio)
    b = round(b1 * (1 - ratio) + b2 * ratio)

    return rgb_to_hex((r, g, b))


def adjust_lightness(hex_color, amount):

    r, g, b = hex_to_rgb(hex_color)

    r /= 255
    g /= 255
    b /= 255

    h, l, s = colorsys.rgb_to_hls(r, g, b)

    l = max(
        0,
        min(
            1,
            l + amount
        )
    )

    r, g, b = colorsys.hls_to_rgb(
        h,
        l,
        s
    )

    return rgb_to_hex(
        (
            round(r * 255),
            round(g * 255),
            round(b * 255),
        )
    )


def complementary_color(hex_color):

    r, g, b = hex_to_rgb(hex_color)

    r /= 255
    g /= 255
    b /= 255

    h, l, s = colorsys.rgb_to_hls(
        r,
        g,
        b
    )

    h = (h + 0.5) % 1

    r, g, b = colorsys.hls_to_rgb(
        h,
        l,
        s
    )

    return rgb_to_hex(
        (
            round(r * 255),
            round(g * 255),
            round(b * 255),
        )
    )


# ==================================================
# Generate Suggestions
# ==================================================

def get_suggestions(color):

    lighter = adjust_lightness(
        color,
        0.20
    )

    light = adjust_lightness(
        color,
        0.10
    )

    darker = adjust_lightness(
        color,
        -0.18
    )

    very_dark = adjust_lightness(
        color,
        -0.30
    )

    complementary = complementary_color(
        color
    )

    white = "#F8F8F5"
    beige = "#E8DCC8"
    gray = "#B8B8B8"

    suggestions = [
        {
            "name": "🤍 أبيض دافئ",
            "color": white,
            "reason": "يعطي إحساسًا بالنظافة والاتساع.",
        },
        {
            "name": "🟤 بيج هادئ",
            "color": beige,
            "reason": "مناسب للديكور الهادئ والدافئ.",
        },
        {
            "name": "🩶 رمادي متوازن",
            "color": gray,
            "reason": "يعطي شكلًا عصريًا ومتوازنًا.",
        },
        {
            "name": "🌤️ درجة أفتح",
            "color": lighter,
            "reason": "مناسبة لو عايز المكان يبدو أفتح.",
        },
        {
            "name": "🎨 درجة فاتحة",
            "color": light,
            "reason": "تحافظ على نفس اللون مع مظهر أخف.",
        },
        {
            "name": "🌑 درجة أغمق",
            "color": darker,
            "reason": "مناسبة للتفاصيل والأثاث.",
        },
        {
            "name": "🖤 درجة داكنة",
            "color": very_dark,
            "reason": "مناسبة للعناصر التي تريد إبرازها.",
        },
        {
            "name": "✨ لون مكمل",
            "color": complementary,
            "reason": "يعطي تباينًا واضحًا وجذابًا.",
        },
    ]

    return suggestions


# ==================================================
# Recommendation Button
# ==================================================

st.write("### ✨ 3. احصل على اقتراحات")

if st.button(
    "🎨 اقترح ألوان للبيت",
    type="primary",
    use_container_width=True,
):

    suggestions = get_suggestions(
        base_color
    )

    st.session_state.home_suggestions = (
        suggestions
    )

    st.session_state.home_base_color = (
        base_color
    )

    st.session_state.home_room = room


# ==================================================
# Results
# ==================================================

if "home_suggestions" in st.session_state:

    suggestions = (
        st.session_state.home_suggestions
    )

    saved_color = (
        st.session_state.home_base_color
    )

    saved_room = (
        st.session_state.home_room
    )

    st.divider()

    st.write("## 🎨 النتيجة")

    st.info(
        f"🏠 المكان: {saved_room}  |  "
        f"🎨 اللون الأساسي: {saved_color}"
    )


    # ==================================================
    # Best Color
    # ==================================================

    best = suggestions[0]

    st.markdown(
        f"""
        <div class="best-box">

        <h3>⭐ اختيار مميز</h3>

        <div
            style="
            background:{best['color']};
            height:100px;
            border-radius:12px;
            margin:15px 0;
            "
        ></div>

        <strong>
        {best['name']}
        </strong>

        <br>

        <span class="hex-code">
        {best['color']}
        </span>

        <p>
        {best['reason']}
        </p>

        </div>
        """,
        unsafe_allow_html=True,
    )


    # ==================================================
    # Color Grid
    # ==================================================

    st.write("### 🖌️ الألوان المقترحة")

    for i in range(0, len(suggestions), 2):

        cols = st.columns(2)

        for j, col in enumerate(cols):

            index = i + j

            if index >= len(suggestions):
                continue

            item = suggestions[index]

            with col:

                st.markdown(
                    f"""
                    <div class="color-card">

                    <div
                        class="color-preview"
                        style="
                        background:{item['color']};
                        "
                    ></div>

                    <div class="color-name">
                    {item['name']}
                    </div>

                    <div class="hex-code">
                    {item['color']}
                    </div>

                    <p>
                    {item['reason']}
                    </p>

                    </div>
                    """,
                    unsafe_allow_html=True,
                )


    # ==================================================
    # CSS Example
    # ==================================================

    st.write("### 💻 استخدام اللون في CSS")

    st.code(
        f"""
/* لون مقترح للديكور */

.room {{
    background-color: {best['color']};
}}
        """,
        language="css",
    )


    # ==================================================
    # New Recommendation
    # ==================================================

    if st.button(
        "🔄 اختيار لون جديد",
        use_container_width=True,
    ):

        if "home_suggestions" in st.session_state:
            del st.session_state.home_suggestions

        if "home_base_color" in st.session_state:
            del st.session_state.home_base_color

        if "home_room" in st.session_state:
            del st.session_state.home_room

        st.rerun()


# ==================================================
# Footer
# ==================================================

st.divider()

st.caption(
    "🏠 CodeBox Home Color Advisor — "
    "اختار اللون المناسب لبيتك بسهولة 🎨"
)