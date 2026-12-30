


import streamlit as st

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Multi-Agent AI System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# 2. SESSION STATE
# --------------------------------------------------

if "task_history" not in st.session_state:
    st.session_state.task_history = []

if "activity_log" not in st.session_state:
    st.session_state.activity_log = []

# --------------------------------------------------
# 3. CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1 {
        color: #4DA8FF;
        font-weight: 800;
    }

    h2, h3 {
        font-weight: 700;
    }

    div.stButton > button {
        background-color: #2563EB;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 10px 22px;
        font-weight: bold;
    }

    div.stButton > button:hover {
        background-color: #1D4ED8;
        color: white;
    }

    .agent-card {
        background: #172554;
        border: 1px solid #2563EB;
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 12px;
        min-height: 125px;
    }

    .agent-card h4 {
        color: #60A5FA;
        margin-bottom: 8px;
    }

    .agent-status {
        color: #22C55E;
        font-size: 13px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 4. AGENT DETAILS
# --------------------------------------------------

agents = {
    "Coordinator Agent": "Coordinates all agents",
    "Research Agent": "Collects relevant information",
    "Analysis Agent": "Analyses collected information",
    "Execution Agent": "Handles assigned tasks",
    "Response Agent": "Prepares the final response"
}


def agent_card(name, description):
    st.markdown(f"""
    <div class="agent-card">
        <h4>{name}</h4>
        <p>{description}</p>
        <div class="agent-status">● Ready</div>
    </div>
    """, unsafe_allow_html=True)


def reset_input():
    st.session_state.user_input = ""


# --------------------------------------------------
# 5. SIDEBAR
# --------------------------------------------------

st.sidebar.title("🤖 Multi-Agent AI")
st.sidebar.markdown("---")

st.sidebar.subheader("Navigation")

page = st.sidebar.radio(
    "Go to:",
    ["Dashboard", "About Project"]
)

st.sidebar.markdown("---")

st.sidebar.caption("BCA Final Year Project")
st.sidebar.caption("Multi-Agent AI System")

st.sidebar.markdown("---")
st.sidebar.subheader("📌 Project Information")

st.sidebar.write("**Project:** Multi-Agent AI System")
st.sidebar.write("**Language:** Python")
st.sidebar.write("**UI Framework:** Streamlit")
st.sidebar.write("**Database:** SQLite")

st.sidebar.markdown("---")
st.sidebar.subheader("🟢 System Status")

st.sidebar.success("UI Application: Running")
st.sidebar.info("AI Agents: Not Connected Yet")
st.sidebar.info("Database: Integration Pending")


# ==================================================
# 6. DASHBOARD PAGE
# ==================================================

if page == "Dashboard":

    st.title("🤖 Multi-Agent AI System")

    st.write(
        "An intelligent system where multiple AI agents "
        "work together to complete tasks."
    )

    st.markdown("---")

    # Dashboard Overview

    st.subheader("📊 Dashboard Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Tasks",
            len(st.session_state.task_history)
        )

    with col2:
        st.metric("Total Agents", 5)

    with col3:
        st.metric(
            "Total Activities",
            len(st.session_state.activity_log)
        )

    st.markdown("---")

    # Agent Status Dashboard

    st.subheader("🤖 Agent Status Dashboard")

    for agent in agents:
        st.write(f"🟢 **{agent}** — Ready")

    st.markdown("---")

    # Task Input

    st.subheader("💬 Ask Your AI Assistant")

    user_input = st.text_area(
        "Enter your task:",
        placeholder="Example: Explain cloud computing...",
        key="user_input"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🚀 Submit Task"):

            if user_input.strip():

                st.session_state.task_history.append(user_input)

                st.session_state.activity_log.append(
                    "Coordinator received a new task."
                )

                st.session_state.activity_log.append(
                    "Task is waiting for agent processing."
                )

                st.success("Your task has been submitted!")

                st.write("Your input:", user_input)

            else:
                st.warning("Please enter a task first.")

    with col2:
        st.button(
            "🔄 Reset Input",
            on_click=reset_input
        )

    st.markdown("---")

    # AI Agent Cards

    st.subheader("🤖 Our AI Agents")

    col1, col2, col3 = st.columns(3)

    with col1:
        agent_card(
            "🔍 Research Agent",
            "Collects relevant information"
        )

    with col2:
        agent_card(
            "📊 Analysis Agent",
            "Analyses collected information"
        )

    with col3:
        agent_card(
            "⚙️ Execution Agent",
            "Handles assigned tasks"
        )

    col4, col5 = st.columns(2)

    with col4:
        agent_card(
            "📝 Response Agent",
            "Prepares the final response"
        )

    with col5:
        agent_card(
            "🎯 Coordinator Agent",
            "Coordinates all agents"
        )

    st.markdown("---")

    # Final Response

    st.subheader("📄 Final AI Response")

    st.info(
        "Your AI-generated response will appear here "
        "after all agents complete their tasks."
    )

    st.markdown("---")

    # Task History

    st.subheader("📚 Task History")

    if st.button("🗑️ Clear Task History"):
        st.session_state.task_history = []
        st.rerun()

    if st.session_state.task_history:

        for index, task in enumerate(
            st.session_state.task_history, 1
        ):
            st.write(f"{index}. {task}")

        history_text = "\n".join(
            st.session_state.task_history
        )

        st.download_button(
            label="📥 Download Task History",
            data=history_text,
            file_name="task_history.txt",
            mime="text/plain"
        )

    else:
        st.info("No tasks submitted yet.")

    st.markdown("---")

    # Activity Log

    st.subheader("📋 Agent Activity Log")

    if st.session_state.activity_log:

        for activity in st.session_state.activity_log:
            st.write("🔹", activity)

        activity_text = "\n".join(
            st.session_state.activity_log
        )

        st.download_button(
            label="📥 Download Activity Log",
            data=activity_text,
            file_name="agent_activity.txt",
            mime="text/plain"
        )

    else:
        st.info("No agent activity yet. Submit a task to begin.")

    if st.button("🧹 Clear Activity Log"):
        st.session_state.activity_log = []
        st.rerun()


# ==================================================
# 7. ABOUT PROJECT PAGE
# ==================================================

elif page == "About Project":

    st.title("ℹ️ About Our Project")

    st.write(
        "Multi-Agent AI System is an intelligent application "
        "where multiple AI agents collaborate to complete "
        "user tasks."
    )

    st.markdown("---")

    st.subheader("🎯 Project Objectives")

    st.write("1. Automate complex tasks.")
    st.write("2. Divide tasks among multiple agents.")
    st.write("3. Improve task analysis.")
    st.write("4. Generate organized responses.")
    st.write("5. Enable collaboration between AI agents.")

    st.markdown("---")

    st.subheader("🤖 Our Five AI Agents")

    for agent, description in agents.items():
        st.write(f"**{agent}:** {description}")

    st.markdown("---")

    st.subheader("💻 Technologies Used")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Artificial Intelligence")
    st.write("- SQLite")

    st.markdown("---")

    st.subheader("📌 Project Information")

    st.write(
        "This project aims to demonstrate how multiple "
        "specialized AI agents can collaborate through "
        "a central Coordinator Agent."
    )

    st.info(
        "AI agent integration and database connectivity "
        "will be implemented in the upcoming development stages."
    )
