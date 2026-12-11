import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Federated AI | Intelligent Platform",
    page_icon="F",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F4F7FB;
}

[data-testid="stSidebar"] {
    background-color: #10243E;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.brand {
    font-size: 23px;
    font-weight: 800;
    color: white;
    padding: 12px 0 4px 0;
}

.brand-sub {
    font-size: 11px;
    color: #A9BCD3;
    letter-spacing: 2px;
    margin-bottom: 30px;
}

.sidebar-footer {
    color: #A9BCD3;
    font-size: 11px;
    border-top: 1px solid #31465F;
    padding-top: 15px;
    margin-top: 35px;
}

.main-title {
    color: #10243E;
    font-size: 30px;
    font-weight: 800;
}

.subtitle {
    color: #718096;
    font-size: 14px;
    margin-bottom: 25px;
}

.hero {
    background: linear-gradient(110deg, #10243E, #1D4774);
    padding: 30px;
    border-radius: 15px;
    color: white;
    margin-bottom: 25px;
}

.hero h2 {
    color: white;
    font-size: 25px;
}

.hero p {
    color: #D5E3F3;
    font-size: 14px;
}

.metric-card, .module-card {
    background: white;
    border: 1px solid #E3EAF2;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 12px;
}

.metric-card {
    min-height: 125px;
}

.metric-label {
    color: #718096;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #10243E;
    font-size: 23px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-note {
    color: #718096;
    font-size: 11px;
    margin-top: 4px;
}

.section-heading {
    color: #10243E;
    font-size: 19px;
    font-weight: 700;
    margin-top: 28px;
    margin-bottom: 14px;
}

.module-card {
    min-height: 150px;
}

.module-card h4 {
    color: #10243E;
    font-size: 16px;
}

.module-card p {
    color: #718096;
    font-size: 13px;
    line-height: 1.6;
}

.status-label {
    color: #167D55;
    font-size: 12px;
    font-weight: 700;
}

.chat-info {
    background: #EAF1F8;
    border-left: 4px solid #27649B;
    padding: 12px 15px;
    border-radius: 6px;
    color: #29445F;
    font-size: 13px;
    margin-bottom: 18px;
}

div.stButton > button {
    border-radius: 7px;
    font-weight: 600;
}

.stChatMessage {
    border: 1px solid #E5EAF0;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE

if "messages" not in st.session_state:
    st.session_state.messages = []


# SIDEBAR

with st.sidebar:

    st.markdown(
        '<div class="brand">FEDERATED AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-sub">INTELLIGENT AI PLATFORM</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "AI Assistant",
            "Personalization",
            "Federated Learning"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("### SYSTEM")
    st.caption("Project Version 1.0")
    st.caption("Local AI Infrastructure")

    st.markdown(
        '<div class="sidebar-footer">Federated Meta-Learning Framework<br>Academic Project</div>',
        unsafe_allow_html=True
    )


# BACKEND STATUS

def get_health():

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=3
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        return None


health = get_health()


# DASHBOARD

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">System overview and platform monitoring</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero">
        <h2>Intelligent Personalization Platform</h2>
        <p>
        A Federated Meta-Learning framework designed to support
        personalized AI experiences across distributed environments.
        </p>
    </div>
    """, unsafe_allow_html=True)

    backend_status = "Connected" if health else "Offline"

    ai_status = (
        "Loaded" if health and health.get("ai_model") == "loaded"
        else "Unavailable"
    )

    maml_status = (
        "Loaded" if health and health.get("personalization") == "loaded"
        else "Unavailable"
    )

    c1, c2, c3, c4 = st.columns(4)

    cards = [
        ("Backend API", backend_status, "FastAPI Service"),
        ("AI Model", ai_status, "Intent Classification"),
        ("MAML Module", maml_status, "Personalization API"),
        ("Chat Messages", str(len(st.session_state.messages)), "Current session")
    ]

    for col, card in zip([c1, c2, c3, c4], cards):

        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{card[0]}</div>
                <div class="metric-value">{card[1]}</div>
                <div class="metric-note">{card[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Core Architecture</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    modules = [
        (
            "01. AI Model",
            "Natural language processing, intent classification and intelligent question answering.",
            "Integrated"
        ),
        (
            "02. Meta-Learning",
            "MAML-based model training and personalization API.",
            "API Available"
        ),
        (
            "03. Federated Learning",
            "Distributed model training and client coordination.",
            "Integration Pending"
        )
    ]

    for col, module in zip([col1, col2, col3], modules):

        with col:
            st.markdown(f"""
            <div class="module-card">
                <h4>{module[0]}</h4>
                <p>{module[1]}</p>
                <div class="status-label">{module[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.info(
        "MAML API is available. Feedback-driven personalization "
        "of actual chat responses is not yet integrated."
    )


# AI ASSISTANT

elif page == "AI Assistant":

    st.markdown(
        '<div class="main-title">AI Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Intelligent conversational interface</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="chat-info">
        Select your response preference and ask a question.
        Your conversation is processed through the local AI backend.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([4, 1])

    with col1:

        response_style = st.selectbox(
            "Response Preference",
            [
                "Balanced",
                "Concise",
                "Detailed",
                "Step-by-step",
                "Technical"
            ],
            key="response_style"
        )

    with col2:

        st.write("")
        st.write("")

        if st.button("Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    st.markdown("---")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_message = st.chat_input("Enter your question...")

    if user_message:

        st.session_state.messages.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):
            st.markdown(user_message)

        with st.chat_message("assistant"):

            with st.spinner("Generating response..."):

                try:

                    response = requests.post(
                        f"{API_URL}/chat",
                        json={
                            "message": user_message,
                            "preference": response_style
                        },
                        timeout=300
                    )

                    response.raise_for_status()

                    data = response.json()

                    ai_response = data.get(
                        "response",
                        "Unable to generate a response."
                    )

                except requests.exceptions.ConnectionError:

                    ai_response = (
                        "Backend connection failed. "
                        "Please start FastAPI."
                    )

                except requests.exceptions.Timeout:

                    ai_response = (
                        "The AI model is taking longer than expected. "
                        "Please try again."
                    )

                except Exception as e:

                    ai_response = f"Error: {str(e)}"

            st.markdown(ai_response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": ai_response
        })


# PERSONALIZATION

elif page == "Personalization":

    st.markdown(
        '<div class="main-title">Personalization</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Meta-learning and user preference management</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero">
        <h2>Meta-Learning Engine</h2>
        <p>
        MAML architecture for adapting models to user-specific
        preferences with limited feedback.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Available Capabilities")

    st.success("MAML model training checkpoint available.")
    st.success("Personalization API endpoint available.")

    st.warning(
        "Feedback collection and automatic personalization "
        "of chat responses are not yet integrated."
    )

    st.markdown("### Supported Response Preferences")

    st.write(
        "Balanced | Concise | Detailed | Step-by-step | Technical"
    )

    st.markdown("### Personalization Architecture")

    st.code(
        "User Feedback -> Support Set -> MAML Adaptation "
        "-> Candidate Scoring -> Personalized Response",
        language="text"
    )


# FEDERATED LEARNING

elif page == "Federated Learning":

    st.markdown(
        '<div class="main-title">Federated Learning</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Distributed learning architecture</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero">
        <h2>Federated Learning Module</h2>
        <p>
        A distributed learning approach where multiple clients
        collaboratively train a global model without centralizing
        their raw local datasets.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Architecture Overview")

    st.markdown("""
    <div class="module-card">
        <h4>Federated Learning Workflow</h4>
        <p>
        1. Local clients maintain their own datasets.<br><br>
        2. Each client performs local model training.<br><br>
        3. Model updates are sent for aggregation.<br><br>
        4. A global model is updated using aggregation.<br><br>
        5. The updated model can be distributed to clients.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.warning(
        "Live client connections, aggregation rounds and "
        "training metrics will be displayed after the "
        "federated learning module is integrated."
    )


# FOOTER

st.markdown("---")

st.markdown(
    "<center style='color:#718096;font-size:12px;'>"
    "FEDERATED AI | Intelligent Personalization Platform"
    "<br>Academic Project | Version 1.0"
    "</center>",
    unsafe_allow_html=True
)