import streamlit as st

from emotion_model import EmotionDetector
from songs import (
    SUPPORTED_LANGUAGES,
    choose_recommendation_language,
    recommend_songs,
    support_message,
)
from storage import (
    authenticate_user,
    create_user,
    get_mood_history,
    init_db,
    save_mood_log,
)


st.set_page_config(
    page_title="BERT Emotion Music Chatbot",
    page_icon=":musical_note:",
    layout="centered",
)


@st.cache_resource
def load_detector():
    return EmotionDetector()


def score_text(score):
    return f"{score * 100:.1f}%"


def show_login_page():
    st.markdown(
        """
        <section class="app-hero">
            <div class="app-kicker">Personal mood vault</div>
            <h1 class="app-title">Welcome Back</h1>
            <p class="app-subtitle">
                Log in to keep a private mood history and get song recommendations
                that remember what you have been feeling over time.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    login_tab, register_tab = st.tabs(["Login", "Create account"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username", key="login_username")
            password = st.text_input("Password", type="password", key="login_password")
            submitted = st.form_submit_button("Login")

        if submitted:
            user = authenticate_user(username, password)
            if user:
                st.session_state.user = user
                st.session_state.messages = [
                    {
                        "role": "assistant",
                        "content": "Tell me how you feel, and I will find songs for that mood.",
                    }
                ]
                st.rerun()
            else:
                st.error("Invalid username or password.")

    with register_tab:
        with st.form("register_form"):
            new_username = st.text_input("Username", key="register_username")
            new_password = st.text_input("Password", type="password", key="register_password")
            created = st.form_submit_button("Create account")

        if created:
            ok, message = create_user(new_username, new_password)
            if ok:
                st.success(message)
            else:
                st.error(message)


st.markdown(
    """
    <style>
    :root {
        --ink: #15202b;
        --muted: #5c6b73;
        --panel: #ffffff;
        --line: rgba(21, 32, 43, 0.12);
        --mint: #34c6a2;
        --coral: #ff7a59;
        --blue: #2f80ed;
        --gold: #f8c14a;
    }
    .stApp {
        background:
            radial-gradient(circle at 18% 12%, rgba(52, 198, 162, 0.18), transparent 28%),
            radial-gradient(circle at 85% 18%, rgba(255, 122, 89, 0.16), transparent 26%),
            linear-gradient(180deg, #f8fbfb 0%, #eef5f4 48%, #e8eff3 100%);
        color: var(--ink);
    }
    header[data-testid="stHeader"] {
        background: rgba(10, 15, 20, 0.92);
    }
    .block-container {
        max-width: 980px;
        padding-top: 3rem;
        padding-bottom: 8rem;
    }
    h1, h2, h3, p, label, span {
        color: var(--ink);
    }
    .app-hero {
        padding: 28px 30px;
        border-radius: 8px;
        border: 1px solid var(--line);
        background:
            linear-gradient(135deg, rgba(255,255,255,0.94), rgba(242,250,247,0.88)),
            linear-gradient(90deg, rgba(52,198,162,0.18), rgba(47,128,237,0.12));
        box-shadow: 0 18px 50px rgba(21, 32, 43, 0.10);
        margin-bottom: 18px;
    }
    .app-kicker {
        display: inline-flex;
        gap: 8px;
        align-items: center;
        padding: 7px 11px;
        border-radius: 999px;
        background: #15202b;
        color: #ffffff;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }
    .app-title {
        margin: 14px 0 8px;
        color: var(--ink);
        font-size: clamp(2rem, 4vw, 3.4rem);
        font-weight: 850;
        line-height: 1.04;
    }
    .app-subtitle {
        max-width: 720px;
        color: var(--muted);
        font-size: 1.03rem;
        line-height: 1.6;
        margin: 0;
    }
    .status-card {
        display: flex;
        justify-content: space-between;
        gap: 18px;
        align-items: center;
        padding: 15px 18px;
        border: 1px solid rgba(47, 128, 237, 0.18);
        border-radius: 8px;
        background: rgba(255, 255, 255, 0.78);
        box-shadow: 0 10px 28px rgba(21, 32, 43, 0.07);
        margin: 10px 0 20px;
    }
    .status-label {
        color: var(--muted);
        font-size: 0.82rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }
    .status-value {
        color: var(--ink);
        font-size: 1.02rem;
        font-weight: 750;
    }
    .status-dot {
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: var(--mint);
        box-shadow: 0 0 0 6px rgba(52, 198, 162, 0.16);
    }
    [data-testid="stChatMessage"] {
        border-radius: 8px;
        border: 1px solid rgba(38, 64, 82, 0.12);
        background: #ffffff;
        color: #16212b;
        box-shadow: 0 12px 30px rgba(21, 32, 43, 0.08);
        margin-bottom: 14px;
        padding: 1rem 1.1rem;
    }
    [data-testid="stChatMessage"] p,
    [data-testid="stChatMessage"] li,
    [data-testid="stChatMessage"] span,
    [data-testid="stChatMessage"] strong,
    [data-testid="stChatMessage"] code {
        color: #16212b;
    }
    [data-testid="stChatMessage"] code {
        background: #eef3f7;
        border: 1px solid rgba(38, 64, 82, 0.12);
        border-radius: 6px;
        padding: 2px 6px;
    }
    .stAlert {
        border-radius: 8px;
        border: 1px solid rgba(47, 128, 237, 0.16);
        box-shadow: 0 10px 24px rgba(21, 32, 43, 0.06);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111820 0%, #172430 100%);
    }
    [data-testid="stSidebar"] * {
        color: #f6faf8;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        border-radius: 8px;
        border-color: rgba(255, 255, 255, 0.18);
        background: rgba(255, 255, 255, 0.08);
    }
    [data-testid="stSidebar"] code {
        color: #17202b;
        background: #f4f7f5;
        border-radius: 6px;
        white-space: pre-wrap;
    }
    [data-testid="stChatInput"] {
        background: rgba(10, 15, 20, 0.94);
        padding: 18px 0 20px;
    }
    [data-testid="stChatInput"] > div {
        max-width: 980px;
        margin: 0 auto;
    }
    [data-testid="stChatInput"] textarea,
    [data-testid="stChatInput"] textarea::placeholder {
        color: #f7faf8;
        font-size: 1rem;
    }
    [data-testid="stChatInput"] textarea {
        background: #252a34;
        border-radius: 8px;
    }
    button[kind="primary"], .stButton button {
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

init_db()

if "user" not in st.session_state:
    show_login_page()
    st.stop()

st.markdown(
    """
    <section class="app-hero">
        <div class="app-kicker">BERT mood engine</div>
        <h1 class="app-title">Emotion Music Chatbot</h1>
        <p class="app-subtitle">
            Share a feeling, choose a language, and get songs tuned to the mood.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

try:
    detector = load_detector()
except Exception as error:
    st.error(
        "The model could not be loaded. Train the Kaggle GoEmotions model first "
        "with `python train.py --download-kaggle`, or make sure the fallback "
        "model can be downloaded from Hugging Face."
    )
    st.exception(error)
    st.stop()

model_label = (
    "fine-tuned bert-base-uncased"
    if detector.is_using_local_model
    else "fallback GoEmotions demo model"
)
st.markdown(
    f"""
    <div class="status-card">
        <div>
            <div class="status-label">Current model</div>
            <div class="status-value">{model_label}</div>
        </div>
        <div class="status-dot"></div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.caption(f"Signed in as {st.session_state.user['username']}")
    if st.button("Logout"):
        st.session_state.clear()
        st.rerun()

    st.title("Tuning")
    selected_language = st.selectbox(
        "Preferred song language",
        SUPPORTED_LANGUAGES,
        index=SUPPORTED_LANGUAGES.index(st.session_state.get("preferred_language", "English")),
    )
    st.session_state.preferred_language = selected_language
    st.header("Try a message")
    st.write("Examples that test context and negation:")
    st.code("I am not angry, just really disappointed.")
    st.code("I thought I would be happy, but I feel empty.")
    st.code("I am scared this will go wrong, but I am trying.")

    st.header("Mood history")
    history = get_mood_history(st.session_state.user["id"])
    if history:
        for item in history[:5]:
            st.markdown(
                f"**{item['emotion']}** "
                f"({item['confidence'] * 100:.1f}%) - {item['language']}"
            )
    else:
        st.write("No moods saved yet.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Tell me how you feel, and I will find songs for that mood.",
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_text = st.chat_input("Type your message...")

if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.markdown(user_text)

    predictions = detector.predict(user_text)
    main_emotion = predictions[0]["emotion"]
    main_score = predictions[0]["score"]
    recommendation_language = choose_recommendation_language(
        user_text,
        st.session_state.preferred_language,
    )
    st.session_state.preferred_language = recommendation_language
    songs = recommend_songs(main_emotion, recommendation_language)
    save_mood_log(
        st.session_state.user["id"],
        user_text,
        main_emotion,
        main_score,
        recommendation_language,
        songs,
    )

    song_lines = "\n".join(
        f"- **{title}** by {artist}"
        for title, artist in songs
    )
    emotion_lines = "\n".join(
        f"- `{item['emotion']}`: {score_text(item['score'])}"
        for item in predictions
    )

    reply = (
        f"I detected **{main_emotion}**.\n\n"
        f"{support_message(main_emotion, recommendation_language)}\n\n"
        f"**{recommendation_language} songs:**\n{song_lines}\n\n"
        f"**Top emotion scores:**\n{emotion_lines}"
    )

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
