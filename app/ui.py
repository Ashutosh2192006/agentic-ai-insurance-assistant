import asyncio
import streamlit as st

from app.agents.coordinator_agent import run_coordinator


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Insurance Assistant",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown(
    """
    <style>
    .main-title {
        font-size: 2.4rem;
        font-weight: 700;
        color: #2563eb;
        margin-bottom: 0;
    }

    .subtitle {
        color: #64748b;
        font-size: 1rem;
        margin-bottom: 25px;
    }

    .stChatMessage {
        border-radius: 12px;
    }

    div[data-testid="stSidebar"] {
        background-color: #f1f5f9;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🛡️ Insurance Assistant")

    st.caption("AI-powered insurance support")

    st.divider()

    st.subheader("About the Project")

    st.write(
        "An AI-powered assistant that uses specialized "
        "agents to answer insurance questions, check "
        "policy coverage and perform calculations."
    )

    st.subheader("Available Agents")

    st.markdown(
        """
        - 📄 **Policy Agent**
          - Answers policy-related questions.
        - 🧮 **Calculation Agent**
          - Performs insurance calculations.
        - 🛡️ **Coverage Agent**
          - Checks coverage information.
        """
    )

    st.divider()

    st.subheader("Sample Questions")

    st.markdown(
        """
        - What is the sum insured?
        - Is dental treatment covered?
        - Calculate my total premium.
        - Apply a 10% discount.
        - Calculate my remaining sum insured.
        """
    )

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by Ollama, Llama 3.2 and Semantic Kernel.")

    st.caption(
        "Demonstration project using fictional policy data."
    )


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<p class="main-title">🛡️ AI Insurance Assistant</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">'
    'Your intelligent assistant for insurance policies, '
    'coverage and premium calculations.'
    '</p>',
    unsafe_allow_html=True
)

st.info(
    "Ask a question about your policy, check coverage "
    "information or perform an insurance calculation."
)


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("agent"):
            st.caption(
                f"🤖 Handled by: {message['agent']}"
            )


# --------------------------------------------------
# USER INPUT
# --------------------------------------------------

question = st.chat_input(
    "Ask about your insurance policy, coverage or premium..."
)


# --------------------------------------------------
# PROCESS USER QUESTION
# --------------------------------------------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Analyzing your question..."):

            try:

                result = asyncio.run(
                    run_coordinator(question)
                )

                response = result["response"]
                agent = result["agent"]

                if isinstance(response, dict):

                    status = response.get(
                        "status",
                        "UNKNOWN"
                    )

                    treatment = response.get(
                        "treatment"
                    ) or "Not identified"

                    message = response.get(
                        "message",
                        ""
                    )

                    st.subheader("Coverage Assessment")

                    if status == "COVERED":
                        st.success(f"Status: {status}")

                    elif status == "EXCLUDED":
                        st.error(f"Status: {status}")

                    elif status == "NOT_SPECIFIED":
                        st.warning(f"Status: {status}")

                    else:
                        st.info(f"Status: {status}")

                    st.markdown(
                        f"**Treatment:** {treatment}"
                    )

                    st.write(message)

                    sources = response.get(
                        "sources",
                        []
                    )

                    if sources:
                        st.caption(
                            "Sources: " + ", ".join(sources)
                        )

                    response_text = (
                        f"**Coverage Status:** {status}\n\n"
                        f"**Treatment:** {treatment}\n\n"
                        f"{message}"
                    )

                    if sources:
                        response_text += (
                            "\n\n**Sources:** "
                            + ", ".join(sources)
                        )

                else:

                    response_text = str(response)

                    st.markdown(response_text)

                st.caption(
                    f"🤖 Handled by: {agent}"
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response_text,
                    "agent": agent
                })

            except Exception as error:

                error_message = (
                    f"An error occurred: {error}"
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })
