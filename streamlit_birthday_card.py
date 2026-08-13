"""
Mamoona's 44th Birthday Card - Streamlit App
A beautiful multi-page birthday card with wishes and Faraz Ahmad Faraz poetry
No external dependencies except streamlit
"""

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Mamoona's 44th Birthday Card 💖",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for beautiful styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@500;700&family=Poppins:wght@400;600&display=swap');

    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}

    /* Main container */
    .main {
        background: linear-gradient(135deg, #feecea 0%, #ffd1dc 50%, #ffe4ec 100%);
        min-height: 100vh;
        padding: 0;
    }

    .block-container {
        padding: 0;
        max-width: 100%;
    }

    /* Card container */
    .birthday-card {
        background: linear-gradient(135deg, #ffffff 0%, #fff8f0 100%);
        border-radius: 30px;
        box-shadow:
            0 25px 50px rgba(255, 120, 130, 0.15),
            0 0 0 1px rgba(255, 120, 130, 0.1),
            inset 0 1px 0 rgba(255, 255, 255, 0.9);
        max-width: 900px;
        margin: 30px auto;
        padding: 40px;
        min-height: 70vh;
        position: relative;
        overflow: hidden;
    }

    .birthday-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 6px;
        background: linear-gradient(90deg, #FF7882, #FFB6C1, #FFD700, #FFB6C1, #FF7882);
        background-size: 200% 100%;
        animation: shimmer 3s linear infinite;
    }

    @keyframes shimmer {
        0% { background-position: 200% 0; }
        100% { background-position: -200% 0; }
    }

    /* Page indicator */
    .page-indicator {
        text-align: center;
        margin-bottom: 20px;
        font-family: 'Dancing Script', cursive;
        font-size: 1.5rem;
        color: #FF7882;
        font-weight: 700;
    }

    /* Content styling */
    .card-content {
        font-family: 'Dancing Script', cursive;
        font-size: 1.4rem;
        line-height: 2;
        color: #333;
        text-align: center;
        padding: 20px;
    }

    .card-content h2 {
        font-family: 'Dancing Script', cursive;
        font-size: 2.2rem;
        color: #FF7882;
        margin-bottom: 20px;
        text-shadow: 2px 2px 4px rgba(255, 120, 130, 0.2);
    }

    .card-content h3 {
        font-family: 'Poppins', sans-serif;
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 30px;
        font-weight: 400;
        letter-spacing: 2px;
    }

    .wish-text {
        font-size: 1.3rem;
        line-height: 2.2;
        margin: 20px 0;
        padding: 0 15px;
    }

    .wish-text em {
        font-style: italic;
        color: #FF7882;
    }

    .wish-text strong {
        color: #FF7882;
        font-weight: 700;
    }

    /* Poetry styling */
    .poetry-container {
        background: linear-gradient(135deg, #fff8e4 0%, #ffe8d0 100%);
        border-radius: 20px;
        padding: 30px;
        margin: 20px 0;
        border: 2px solid #FFD700;
        box-shadow: 0 10px 30px rgba(255, 215, 0, 0.2);
    }

    .poetry-text {
        font-family: 'Dancing Script', cursive;
        font-size: 1.5rem;
        line-height: 2.5;
        color: #333;
        text-align: center;
        direction: rtl;
    }

    .poetry-author {
        font-family: 'Poppins', sans-serif;
        font-size: 1.1rem;
        color: #FF7882;
        font-weight: 600;
        text-align: right;
        margin-top: 15px;
        direction: rtl;
    }

    /* Final message */
    .final-message {
        font-size: 2.5rem;
        font-weight: 800;
        color: #FFD700;
        text-shadow:
            0 0 10px #FF7882,
            0 0 20px #FF7882,
            0 0 30px #FFD700;
        animation: pulse 2s ease-in-out infinite;
        margin: 30px 0;
        font-family: 'Dancing Script', cursive;
    }

    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }

    .malka-title {
        font-size: 1.8rem;
        color: #FF7882;
        font-weight: 700;
        margin-top: 20px;
        font-family: 'Dancing Script', cursive;
    }

    /* Navigation buttons */
    .nav-container {
        display: flex;
        justify-content: center;
        gap: 20px;
        margin-top: 40px;
        padding-top: 20px;
        border-top: 2px dashed #FF7882;
    }

    .stButton > button {
        background: linear-gradient(135deg, #FF7882, #ff5a65) !important;
        color: white !important;
        border: 2px solid white !important;
        border-radius: 30px !important;
        padding: 12px 35px !important;
        font-size: 1.1rem !important;
        font-family: 'Dancing Script', cursive !important;
        font-weight: 700 !important;
        box-shadow: 0 6px 20px rgba(255, 120, 130, 0.4) !important;
        transition: all 0.3s ease !important;
        width: auto !important;
    }

    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 10px 30px rgba(255, 120, 130, 0.6) !important;
        background: linear-gradient(135deg, #ff5a65, #FF7882) !important;
    }

    .stButton > button:active {
        transform: translateY(0) !important;
    }

    /* Decorative elements */
    .decorative-hearts {
        text-align: center;
        font-size: 2rem;
        margin: 20px 0;
        animation: float 3s ease-in-out infinite;
    }

    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }

    .heart-divider {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 15px;
        margin: 25px 0;
    }

    .heart-divider::before,
    .heart-divider::after {
        content: '♥';
        color: #FF7882;
        font-size: 1.5rem;
        animation: heartbeat 1.5s ease-in-out infinite;
    }

    @keyframes heartbeat {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.3); }
    }

    .heart-divider span {
        width: 60px;
        height: 2px;
        background: linear-gradient(90deg, transparent, #FF7882, transparent);
    }

    /* Responsive */
    @media (max-width: 768px) {
        .birthday-card {
            margin: 15px;
            padding: 25px 20px;
            border-radius: 20px;
        }
        .card-content {
            font-size: 1.1rem;
        }
        .card-content h2 {
            font-size: 1.6rem;
        }
        .final-message {
            font-size: 1.8rem;
        }
        .poetry-text {
            font-size: 1.2rem;
        }
        .stButton > button {
            padding: 10px 25px !important;
            font-size: 1rem !important;
        }
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for page navigation
if 'current_page' not in st.session_state:
    st.session_state.current_page = 1

# Total pages
TOTAL_PAGES = 5

# Page content data
PAGES = {
    1: {
        "title": "🎂 Happy 44th Birthday Mamoona! 🎂",
        "subtitle": "Page 1 of 5",
        "wishes": [
            "✨ Aaj ek khaas din hai... Aaj woh insaan paida hui thi jisne hamari zindagi ko ek nayi pehchaan di.",
            "🌸 44 saal... Har saal aapne muskurake guzaara, har saal aapne himmat dikhayi, har saal aapne sab ka dil jeeta.",
            "💕 Yeh card sirf ek greeting nahi hai... Yeh hai hamari dil ki baat, har page mein kuch khaas hai sirf aapke liye.",
            "🎁 Aapki zindagi mein hamesha khushiyon ke phool khilte rahein, aur har pal aapko pyaar mile."
        ]
    },
    2: {
        "title": "💪 Meri Taaqat, Mera Sahara",
        "subtitle": "Page 2 of 5",
        "wishes": [
            "🌧️ Har musibat mein aapne himmat dikhayi... Jab bhi toofan aaya, aap uska saamna karti rahin.",
            "🌿 Aap woh shaakh hain jo har hawa mein jhukti hai magar todti nahi - yehi aapki qeemat hai.",
            "❤️ Har dard ko chupake muskurati rahin, har aansu ko pein kar sab ko hasati rahin. Aap mein ek asa qudrat hai jo kam logon mein hoti hai.",
            "✨ \"Waqt aapke saath hai, taqdeer aapke qadam choomti hai... Jo bhi aap chaho woh paana aapki kismat mein likha hai.\""
        ]
    },
    3: {
        "title": "👑 Meri Queen, Meri Malka",
        "subtitle": "Page 3 of 5",
        "wishes": [
            "💝 Aap hamari Malka hain, hamari Queen, hamari sabse pyari Mamoona...",
            "🌟 Aapki muskaan mein jadoo hai, aapki awaaz mein sukoon hai, aapki baatein dil ko chu jaati hain.",
            "🌸 44 saal mein aapne kai rishte nibhaye, kai dil jeete, kai zindagiyon mein ujala laye.",
            "🤲 Allah aapko hamesha khush rakhe, aapke chehre se woh muskaan kabhi na jaye jo sab ka dil jeeti hai.",
            "💕 \"Har dua mein aapka zikr hai, har khwab mein aapka chehra hai... Aap woh tohfa ho jo Rab ne hamare liye bheja.\""
        ]
    },
    4: {
        "title": "💫 Yaadein aur Khwab",
        "subtitle": "Page 4 of 5",
        "wishes": [
            "📸 Har yaad aapke saath judi hai - wo hansi, wo baatein, wo choti choti khushiyan.",
            "🌙 Raat ke sapno mein bhi aap hi aap hain... Aapki muskaan mere khwabon ko roshan karti hai.",
            "🕊️ Zindagi ka har lamha aapke saath guzarna chahta hoon, kyunki aapke bina sab adhoora lagta hai.",
            "💖 Aap meri zindagi ki sabse khoobsurat kahani hain, jiska har chapter pyaar se bhara hai.",
            "✨ \"Aap sirf birthday girl nahi, aap meri zindagi ka sabse anmol hissa hain.\""
        ]
    },
    5: {
        "title": "💖 Forever & Always",
        "subtitle": "Page 5 of 5 - The Final Page",
        "is_final": True,
        "poetry": "Zindagi mein hum kabhi aankhein na jhukaayenge,\nJo bhi hum ne kaha, woh dil mein bas gaya...\nAap jaisa koi mil gaya humein,\nBas waqt aapke naam ho gaya.",
        "poet": "— Faraz Ahmad Faraz",
        "final_message": "❤️ I Love You My Malka ❤️",
        "malka_title": "👑 Mamoona My Malka 👑"
    }
}

def render_page(page_num):
    """Render a specific page of the birthday card"""
    page = PAGES[page_num]

    st.markdown(f"""
    <div class="birthday-card">
        <div class="page-indicator">{page['subtitle']}</div>
        <div class="card-content">
            <h2>{page['title']}</h2>
    """, unsafe_allow_html=True)

    if page.get('is_final'):
        # Final page with poetry
        st.markdown("""
            <div class="decorative-hearts">💖 💕 💖</div>
            <div class="heart-divider"><span></span></div>
        """, unsafe_allow_html=True)

        # Poetry container
        poetry_lines = page['poetry'].split('\n')
        poetry_html = '<div class="poetry-container"><div class="poetry-text">'
        for line in poetry_lines:
            poetry_html += f'<em>{line}</em><br>'
        poetry_html += f'</div><div class="poetry-author">{page["poet"]}</div></div>'
        st.markdown(poetry_html, unsafe_allow_html=True)

        st.markdown("""
            <div class="heart-divider"><span></span></div>
        """, unsafe_allow_html=True)

        # Final message
        st.markdown(f"""
            <div class="final-message">{page['final_message']}</div>
            <div class="malka-title">{page['malka_title']}</div>
            <div class="decorative-hearts">💖 💕 💖 💕 💖</div>
        """, unsafe_allow_html=True)
    else:
        # Regular pages with wishes
        for i, wish in enumerate(page['wishes']):
            st.markdown(f'<div class="wish-text">{wish}</div>', unsafe_allow_html=True)

        st.markdown("""
            <div class="heart-divider"><span></span></div>
            <div class="decorative-hearts">💖 💕 💖</div>
        """, unsafe_allow_html=True)

    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)

def navigation_buttons():
    """Render navigation buttons"""
    col1, col2, col3 = st.columns([1, 2, 1])

    with col1:
        if st.session_state.current_page > 1:
            if st.button("← Previous", key="prev_btn", use_container_width=True):
                st.session_state.current_page -= 1
                st.rerun()

    with col2:
        # Page indicator dots
        dots_html = '<div style="text-align: center; margin-top: 10px;">'
        for i in range(1, TOTAL_PAGES + 1):
            if i == st.session_state.current_page:
                dots_html += '<span style="display: inline-block; width: 12px; height: 12px; border-radius: 50%; background: #FF7882; margin: 0 5px; box-shadow: 0 0 10px #FF7882;"></span>'
            else:
                dots_html += '<span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #FFB6C1; margin: 0 5px; opacity: 0.6;"></span>'
        dots_html += '</div>'
        st.markdown(dots_html, unsafe_allow_html=True)

    with col3:
        if st.session_state.current_page < TOTAL_PAGES:
            if st.button("Next →", key="next_btn", use_container_width=True):
                st.session_state.current_page += 1
                st.rerun()
        else:
            # On final page, show a special button
            if st.button("💖 Restart 💖", key="restart_btn", use_container_width=True):
                st.session_state.current_page = 1
                st.rerun()

def main():
    # Add some confetti effect on load
    if 'confetti_shown' not in st.session_state:
        st.session_state.confetti_shown = True
        st.balloons()

    # Render current page
    render_page(st.session_state.current_page)

    # Navigation
    st.markdown("<br>", unsafe_allow_html=True)
    navigation_buttons()

    # Footer
    st.markdown("""
    <div style="text-align: center; padding: 20px; color: #FF7882; font-family: 'Dancing Script', cursive; font-size: 1.2rem;">
        Made with ❤️ for Mamoona's 44th Birthday
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()