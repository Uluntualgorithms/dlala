import streamlit as st
import random

st.set_page_config(page_title="IsiZulu-Wordle", layout="centered")

# ==================================================
# Sidebar
# ==================================================
with st.sidebar:
    st.markdown("### 👥 Umlobi wohlelo")
    st.info(
        "**Lolu hlelo lusungulwe ngu:**\n\n"
        "🎓 **Mthuli Buthelezi**\n\n"
        "🎓 **Ubuchwepheshe boLuntu**\n\n"
        "**ubuchwephesheboluntu@gmail.com**"
    )

# ==================================================
# IsiZulu words (COMPLETE + FIXED)
# ==================================================
WORDS = [
    "pheka","wothi","khuma","thela","thula","thena","phuma","thuma","phuza","khula",
    "xubha","phula","lokhu","zonke","ntula","bhema","chela","vutha","butha","qhuba",
    "khiza","shona","vunwa","khuza","isimo","umusa","yipha","yidla","nweba","bheka",
    "bhula","iqhwa","umoya","ubuso","elama","centa","bukwa","bopha","ilifu","elula",
    "ubaba","umama","usisi","klama","xosha","ulimi","isisu","inunu","ilisu","senga",
    "indlu","gwaza","nxese","bhaka","igazi","uzalo","isono","esula","yimba","nyela",
    "izulu","zalwa","hlela","shela","usebe","phuka","inoni","izolo","sonta","amasu",
    "amafu","itshe","ipapa","igula","iliso","ihaba","ikati","ukusa","umufi","ukona",
    "yenda","bhala","ibala","futha","funda","hlola","donsa","shuba","lotha","iholo",
    "isilo","ixoxo","hhema","xosha","ubisi","solwa","icici","yizwa","sitha","felwa",
    "zwela","cwila","ndiza","iqoqo","isiko","usiko"
]

WORDS = sorted(set(w for w in WORDS if len(w) == 5))

# ==================================================
# Session state
# ==================================================
if "target" not in st.session_state:
    st.session_state.target = random.choice(WORDS)
    st.session_state.row = 0
    st.session_state.attempts = []
    st.session_state.colours = []
    st.session_state.game_over = False

# ==================================================
# Title
# ==================================================
st.markdown("<h1 style='text-align:center;'>IsiZulu-Wordle</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center;'>Faka izinhlamvu ezinhlanu. Cindezela u-<b>ENTER</b> ukuqinisekisa umugqa.</p>",
    unsafe_allow_html=True
)

# ==================================================
# Colour logic
# ==================================================
def evaluate(guess, target):
    used = {c: target.count(c) for c in set(target)}
    result = ["⬜"] * 5

    for i in range(5):
        if guess[i] == target[i]:
            result[i] = "🟩"
            used[guess[i]] -= 1

    for i in range(5):
        if result[i] == "⬜" and used.get(guess[i], 0) > 0:
            result[i] = "🟨"
            used[guess[i]] -= 1

    return result

# ==================================================
# Display grid (past attempts)
# ==================================================
for guess, colours in zip(st.session_state.attempts, st.session_state.colours):
    cols = st.columns(5)
    for i, col in enumerate(cols):
        col.markdown(
            f"""
            <div style="
                width:64px;
                height:64px;
                display:flex;
                flex-direction:column;
                align-items:center;
                justify-content:center;
                font-size:28px;
                font-weight:bold;
                background:#121213;
                border:2px solid #3a3a3c;
                border-radius:6px;
            ">
                <div>{guess[i].upper()}</div>
                <div>{colours[i]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

# ==================================================
# Active row
# ==================================================
if not st.session_state.game_over and st.session_state.row < 6:

    st.info(f"👉 Umzamo #{st.session_state.row + 1} / 6")

    with st.form(key=f"row_{st.session_state.row}"):
        cols = st.columns(5)
        letters = [
            cols[i].text_input("", max_chars=1, label_visibility="collapsed")
            for i in range(5)
        ]
        submitted = st.form_submit_button("ENTER")

    if submitted:
        guess = "".join(letters).lower()

        if len(guess) != 5 or not guess.isalpha():
            st.warning("❌ Faka izinhlamvu ezinhlanu kuphela.")
        elif guess not in WORDS:
            st.warning("⚠️ Leli gama alikho ohlwini lwesiZulu.")
        else:
            colours = evaluate(guess, st.session_state.target)
            st.session_state.attempts.append(guess)
            st.session_state.colours.append(colours)
            st.session_state.row += 1

            if guess == st.session_state.target:
                st.success("🎉 Siyakuhalalisela! Ulitholile igama!")
                st.session_state.game_over = True
            elif st.session_state.row == 6:
                st.error(
                    f"😢 Umdlalo uphelile. Igama obekumele ulithole yileli elithi: **{st.session_state.target.upper()}**"
                )
                st.session_state.game_over = True

            st.rerun()

# ==================================================
# Restart
# ==================================================
if st.session_state.game_over:
    if st.button("🔄 Qala Kabusha"):
        st.session_state.clear()
        st.rerun()

# ==================================================
# Footer
# ==================================================
st.markdown("---")
st.markdown(
    """
    <div style='text-align:center; color:#666;'>
        <p><strong>🔬 Uhlelo LwesiZulu Lokudlala kanye Nokufunda Ngokubumba Amagama esiZulu</strong></p>
        <p><em>· Uhlelo Lwesizindalwazi Lokucwaninga kanye Nokufunda Ulimi LwesiZulu</em></p>
    </div>
    """,
    unsafe_allow_html=True
)
