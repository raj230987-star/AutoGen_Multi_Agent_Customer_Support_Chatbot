
import streamlit as st
import asyncio
import time
from support_agents import customer_support

# Page configuration
st.set_page_config(
    page_title="Multi-Agent Customer Support",
    page_icon="🤖",
    layout="wide"
)

# Department configuration
DEPARTMENTS = {
    "IT": {
        "name": "IT Department",
        "icon": "💻"
    },
    "ADMIN": {
        "name": "Admin Department",
        "icon": "🏢"
    },
    "ACCOUNTS": {
        "name": "Accounts Department",
        "icon": "💰"
    },
    "PURCHASE": {
        "name": "Purchase Department",
        "icon": "🛒"
    },
    "GENERAL": {
        "name": "General Support",
        "icon": "🤖"
    }
}

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:

    st.title("🤖 Support Assistant")

    st.subheader("Manager Agent")

    st.info(
        "Analyzes your question and automatically "
        "assigns it to the relevant department."
    )

    st.subheader("Available Department Agents")

    st.success("💻 IT Department")
    st.success("🏢 Admin Department")
    st.success("💰 Accounts Department")
    st.success("🛒 Purchase Department")

    st.divider()

    st.subheader("Sample Questions")

    st.markdown("""
    **💻 IT**
    - My laptop is not connecting to Wi-Fi.

    **🏢 Admin**
    - How can I apply for casual leave?

    **💰 Accounts**
    - How can I claim travel reimbursement?

    **🛒 Purchase**
    - How can I raise a purchase order?
    """)

    st.divider()

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by AutoGen and OpenAI")


# Main page
st.title("🤖 Multi-Agent Customer Support Chatbot")

st.markdown(
    "An intelligent AI-powered support system with "
    "automatic department routing."
)

st.divider()

# Department overview
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("💻 IT Department", "Available")

with col2:
    st.metric("🏢 Admin Department", "Available")

with col3:
    st.metric("💰 Accounts Department", "Available")

with col4:
    st.metric("🛒 Purchase Department", "Available")

st.divider()

# Welcome message
if not st.session_state.messages:

    with st.chat_message("assistant", avatar="🤖"):

        st.markdown("""
        ### Welcome to Customer Support!

        I am your AI-powered support assistant.

        You can ask questions related to:

        - 💻 IT and technical support
        - 🏢 Administration
        - 💰 Accounts and finance
        - 🛒 Purchase and procurement

        Our Manager Agent will automatically
        connect you with the appropriate
        department agent.

        **How can I assist you today?**
        """)


# Display previous chat messages
for message in st.session_state.messages:

    if message["role"] == "user":

        with st.chat_message("user"):
            st.markdown(message["content"])

    else:

        department = DEPARTMENTS.get(
            message["department"],
            DEPARTMENTS["GENERAL"]
        )

        with st.chat_message(
            "assistant",
            avatar=department["icon"]
        ):

            st.success(
                f"Manager Agent → {department['name']}"
            )

            st.markdown(
                f"**{department['icon']} "
                f"{department['name']} Agent**"
            )

            st.markdown(message["content"])

            st.caption(
                f"Agent: {message['agent']} | "
                f"Response time: "
                f"{message['response_time']:.2f} seconds"
            )


# User input
user_question = st.chat_input(
    "Ask your support question..."
)

if user_question and user_question.strip():

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_question)

    # Process user question
    with st.chat_message("assistant", avatar="🤖"):

        try:

            start_time = time.perf_counter()

            with st.spinner(
                "Manager Agent is analyzing your "
                "question and contacting the "
                "relevant department..."
            ):

                result = asyncio.run(
                    customer_support(user_question)
                )

            response_time = (
                time.perf_counter() - start_time
            )

            department = DEPARTMENTS.get(
                result["department"],
                DEPARTMENTS["GENERAL"]
            )

            # Display routing information
            st.success(
                f"Manager Agent → {department['name']}"
            )

            st.markdown(
                f"**{department['icon']} "
                f"{department['name']} Agent**"
            )

            # Display department agent response
            st.markdown(result["response"])

            st.caption(
                f"Agent: {result['agent']} | "
                f"Response time: "
                f"{response_time:.2f} seconds"
            )

            # Store assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": result["response"],
                "department": result["department"],
                "agent": result["agent"],
                "response_time": response_time
            })

        except Exception as error:

            st.error(
                "Unable to process your request. "
                "Please check your configuration "
                "and try again."
            )

            st.caption(str(error))
