
import streamlit as st
from chatbot import chatbot_response

st.set_page_config(
    page_title="ChatBuddy",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


def new_chat():
    st.session_state.messages = []
    st.session_state.chat_started = False


if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_started" not in st.session_state:
    st.session_state.chat_started = False


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0B1020;
    color: #F1F5F9;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #11182B;
    border-right: 1px solid #26314A;
}

[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    color: #A78BFA;
}

.brand-sub {
    font-size: 11px;
    color: #8995AD;
    letter-spacing: 1px;
    margin-top: 5px;
    margin-bottom: 35px;
}

.sidebar-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #8995AD;
    margin-top: 30px;
    margin-bottom: 15px;
}

.sidebar-info {
    color: #8995AD;
    font-size: 12px;
    line-height: 1.7;
}

.welcome {
    text-align: center;
    padding-top: 115px;
}

.robot {
    font-size: 65px;
    margin-bottom: 15px;
}

.welcome-title {
    font-size: 36px;
    font-weight: 800;
    color: #E2E8F0;
}

.welcome-text {
    color: #94A3B8;
    font-size: 15px;
    margin-top: 12px;
}

div[data-testid="stChatMessage"] {
    background: #151E33 !important;
    border: 1px solid #354363 !important;
    border-radius: 14px !important;
    padding: 16px;
    margin-bottom: 14px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] div {
    color: #F1F5F9 !important;
}

[data-testid="stChatInput"] {
    background-color: #151E33 !important;
    border: 1px solid #6554A6 !important;
    border-radius: 16px !important;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #A78BFA !important;
}

[data-testid="stChatInput"] textarea,
[data-testid="stChatInput"] textarea:focus {
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
    caret-color: #7C3AED !important;
    background-color: transparent !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #94A3B8 !important;
    -webkit-text-fill-color: #94A3B8 !important;
    opacity: 1 !important;
}

[data-testid="stBottom"] {
    background: #0B1020 !important;
}

[data-testid="stBottom"] > div {
    background: #0B1020 !important;
}

[data-testid="stChatInput"] button {
    background: #7C3AED !important;
    border-radius: 10px !important;
}

.stButton > button {
    border-radius: 11px;
    min-height: 45px;
    background: #18243C;
    color: #E2E8F0;
    border: 1px solid #354363;
}

.stButton > button:hover {
    background: #29244C;
    border-color: #A78BFA;
    color: white;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #7C3AED, #4F46E5);
    border: none;
    color: white;
}

.footer {
    color: #64748B;
    text-align: center;
    font-size: 11px;
    padding-top: 25px;
}

#MainMenu, footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


with st.sidebar:

    st.markdown(
        '<div class="brand">✦ ChatBuddy</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-sub">YOUR PERSONAL VIRTUAL ASSISTANT</div>',
        unsafe_allow_html=True
    )

    st.button(
        "＋  New Chat",
        use_container_width=True,
        type="primary",
        on_click=new_chat
    )

    st.markdown(
        '<div class="sidebar-label">YOUR CONVERSATION</div>',
        unsafe_allow_html=True
    )

    if st.session_state.messages:
        st.markdown("💬 Current Conversation")
        st.caption(
            f"{len(st.session_state.messages)} messages"
        )
    else:
        st.markdown(
            '<div class="sidebar-info">'
            'No active conversation. Start a new chat!'
            '</div>',
            unsafe_allow_html=True
        )

    st.markdown("---")

    if st.button("🗑️  Clear Chat", use_container_width=True):
        new_chat()
        st.rerun()

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-label">ABOUT CHATBUDDY</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-info">'
        'A simple rule-based chatbot designed to make '
        'every conversation easy and enjoyable.'
        # '<br><br>⚡ Python + Streamlit'
        '</div>',
        unsafe_allow_html=True
    )


if not st.session_state.messages:

    st.markdown("""
    <div class="welcome">
        <div class="robot">🤖</div>
        <div class="welcome-title">Hello, I'm ChatBuddy.</div>
        <div class="welcome-text">
            Your little virtual assistant, ready for a conversation.
            <br>
            Type a message below to get started.
        </div>
    </div>
    """, unsafe_allow_html=True)


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


user_input = st.chat_input("Message ChatBuddy...")

if user_input:

    st.session_state.chat_started = True

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    response = chatbot_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()


st.markdown(
    '<div class="footer">'
    'ChatBuddy · Powered by Python and predefined conversational rules'
    '</div>',
    unsafe_allow_html=True
)
