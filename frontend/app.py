import streamlit as st
import requests
from datetime import datetime

API_URL = "http://127.0.0.1:8000"


# PAGE CONFIGURATION

st.set_page_config(
    page_title="Federated AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# PROFESSIONAL LIGHT THEME

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #f5f7fb !important;
    color: #1e293b !important;
}

[data-testid="stSidebar"] {
    background-color: #ffffff !important;
    border-right: 1px solid #e2e8f0;
}

[data-testid="stSidebar"] * {
    color: #1e293b !important;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #2563eb !important;
}

.subtitle {
    color: #64748b !important;
    font-size: 14px;
}

.stApp p,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #1e293b;
}

[data-testid="stMetric"] {
    background-color: #ffffff !important;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}

[data-testid="stMetric"] label,
[data-testid="stMetricValue"] {
    color: #1e293b !important;
}

.stButton > button {
    background-color: #2563eb !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px;
    font-weight: 600;
    padding: 8px 16px;
}

.stButton > button:hover {
    background-color: #1d4ed8 !important;
    color: #ffffff !important;
}

.info-card {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 15px;
}

[data-testid="stChatMessage"] {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
}

[data-testid="stChatInput"] {
    background-color: #ffffff;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE

if "messages" not in st.session_state:
    st.session_state.messages = []

if "feedback_count" not in st.session_state:
    st.session_state.feedback_count = 0


# BACKEND CONNECTION

def check_backend():

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )

        return response.status_code == 200

    except requests.RequestException:
        return False


# FEEDBACK FUNCTION

def send_feedback(message, response, preference, liked):

    try:

        result = requests.post(
            f"{API_URL}/feedback",
            json={
                "message": message,
                "response": response,
                "preference": preference,
                "liked": liked
            },
            timeout=10
        )

        result.raise_for_status()

        return True

    except requests.RequestException as error:

        st.error(f"Feedback Error: {error}")

        return False


# SIDEBAR

with st.sidebar:

    st.markdown("# 🤖 Federated AI")

    st.caption("Intelligent AI Assistant Platform")

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "AI Assistant",
            "Personalization",
            "Federated Learning"
        ]
    )

    st.markdown("---")

    backend_status = check_backend()

    if backend_status:
        st.success("Backend Connected")
    else:
        st.error("Backend Disconnected")

    st.markdown("---")

    st.caption("Federated Meta-Learning Project")
    st.caption("Version 1.0")


# DASHBOARD

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Welcome to your Federated AI Platform</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Chat Messages",
            len(st.session_state.messages)
        )

    with col2:

        st.metric(
            "Feedback Submitted",
            st.session_state.feedback_count
        )

    with col3:

        st.metric(
            "Backend Status",
            "Online" if backend_status else "Offline"
        )

    st.markdown("---")

    st.subheader("System Overview")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">
            <h3>🤖 AI Assistant</h3>
            <p>Ask questions and receive AI-generated responses.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
            <h3>🧠 Personalization</h3>
            <p>Collect user feedback for future preference adaptation.</p>
        </div>
        """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">
            <h3>🌐 Federated Learning</h3>
            <p>Test the federated global model.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
            <h3>👍 User Feedback</h3>
            <p>Submit Like and Dislike feedback on AI responses.</p>
        </div>
        """, unsafe_allow_html=True)


# AI ASSISTANT

elif page == "AI Assistant":

    st.markdown(
        '<div class="main-title">🤖 AI Assistant</div>',
        unsafe_allow_html=True
    )

    st.caption("Chat with your intelligent AI assistant.")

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

        if st.button("Clear Chat", use_container_width=True):

            st.session_state.messages = []

            st.rerun()

    st.markdown("---")

    # DISPLAY CHAT HISTORY

    for index, message in enumerate(st.session_state.messages):

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant":

                if message.get("user_message") is not None:

                    if not message.get("feedback_sent", False):

                        col1, col2 = st.columns(2)

                        with col1:

                            if st.button(
                                "👍 Like",
                                key=f"like_{index}"
                            ):

                                success = send_feedback(
                                    message["user_message"],
                                    message["content"],
                                    message["preference"],
                                    1
                                )

                                if success:

                                    message["feedback_sent"] = True

                                    st.session_state.feedback_count += 1

                                    st.success(
                                        "Thank you! Feedback submitted."
                                    )

                                    st.rerun()

                        with col2:

                            if st.button(
                                "👎 Dislike",
                                key=f"dislike_{index}"
                            ):

                                success = send_feedback(
                                    message["user_message"],
                                    message["content"],
                                    message["preference"],
                                    0
                                )

                                if success:

                                    message["feedback_sent"] = True

                                    st.session_state.feedback_count += 1

                                    st.success(
                                        "Feedback submitted."
                                    )

                                    st.rerun()

                    else:

                        st.caption("✓ Feedback submitted")

    # CHAT INPUT

    user_message = st.chat_input("Ask anything...")

    if user_message:

        st.session_state.messages.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):

            st.markdown(user_message)

        with st.chat_message("assistant"):

            with st.spinner("AI is thinking..."):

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

                    result = response.json()

                    ai_response = result.get(
                        "response",
                        result.get("message", str(result))
                    )

                except requests.RequestException as error:

                    ai_response = (
                        "Unable to connect to the AI backend. "
                        f"Please check the backend server. Error: {error}"
                    )

            st.markdown(ai_response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": ai_response,
            "user_message": user_message,
            "preference": response_style,
            "feedback_sent": False
        })

        st.rerun()


# PERSONALIZATION

elif page == "Personalization":

    st.markdown(
        '<div class="main-title">🧠 Personalization</div>',
        unsafe_allow_html=True
    )

    st.caption("User preference and feedback management")

    st.markdown("---")

    st.subheader("Available Response Styles")

    styles = [
        "Balanced",
        "Concise",
        "Detailed",
        "Step-by-step",
        "Technical"
    ]

    for style in styles:

        st.markdown(f"✓ {style}")

    st.markdown("---")

    st.subheader("Feedback System")

    st.info(
        "Like and Dislike feedback collection is integrated "
        "with the backend."
    )

    st.metric(
        "Feedback Submitted This Session",
        st.session_state.feedback_count
    )

    st.warning(
        "Automatic MAML-based preference adaptation is still "
        "under development. Feedback is currently being stored "
        "for future personalization."
    )


# FEDERATED LEARNING

elif page == "Federated Learning":

    st.markdown(
        '<div class="main-title">🌐 Federated Learning</div>',
        unsafe_allow_html=True
    )

    st.caption("Test the trained Federated Global Model")

    st.markdown("---")

    st.subheader("Federated Model Prediction")

    st.write(
        "Enter 8 numerical features to test the global model."
    )

    features = []

    cols = st.columns(4)

    for i in range(8):

        with cols[i % 4]:

            value = st.number_input(
                f"Feature {i + 1}",
                value=0.5,
                step=0.1,
                key=f"feature_{i}"
            )

            features.append(float(value))

    st.markdown("---")

    if st.button(
        "Run Federated Prediction",
        use_container_width=True
    ):

        try:

            with st.spinner("Running federated model..."):

                response = requests.post(
                    f"{API_URL}/federated-predict",
                    json={
                        "features": features
                    },
                    timeout=30
                )

                response.raise_for_status()

                result = response.json()

            st.success("Prediction Completed")

            st.subheader("Prediction Result")

            st.json(result)

        except requests.RequestException as error:

            st.error(
                f"Prediction failed. Check backend connection. {error}"
            )

    st.markdown("---")

    st.subheader("Federated Learning Information")

    st.markdown("""
    - Federated Global Model
    - Distributed Model Training
    - Multiple Client Support
    - Global Model Aggregation
    - Local Model Evaluation
    """)


# FOOTER

st.markdown("---")

st.caption(
    "Federated Meta-Learning AI Assistant | "
    f"Last Updated: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
)