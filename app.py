
import streamlit as st
import pandas as pd

from chatbot import FAQChatbot

from database import (
    create_database,
    save_chat,
    save_feedback,
    get_chat_history,
    get_feedback
)

from analytics import (
    create_category_chart,
    create_feedback_chart,
    calculate_statistics
)


# PAGE CONFIGURATION
st.set_page_config(
    page_title="QueryMate AI",
    page_icon="🤖",
    layout="wide"
)


# CUSTOM DESIGN
st.markdown("""
<style>

.stApp {
    background-color: #f7f5ff;
}

.main-title {
    font-size: 38px;
    font-weight: bold;
    color: #49308c;
}

.subtitle {
    color: #77718b;
    font-size: 16px;
}

section[data-testid="stSidebar"] {
    background-color: #21164b;
}

section[data-testid="stSidebar"] * {
    color: white;
}

div.stButton > button {
    border-radius: 12px;
    border: 1px solid #d8cef5;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)


# INITIALIZATION
create_database()


@st.cache_resource
def load_chatbot():
    return FAQChatbot("faq_data.csv")


bot = load_chatbot()


# SESSION STATE
if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_question" not in st.session_state:
    st.session_state.last_question = ""


# SIDEBAR
st.sidebar.title("🤖 QueryMate AI")

st.sidebar.caption("Smart FAQ Assistant")

page = st.sidebar.radio(
    "Navigation",
    [
        "Chatbot",
        "FAQ Library",
        "Analytics",
        "Chat History"
    ]
)

st.sidebar.divider()

st.sidebar.success("Assistant Online")

st.sidebar.markdown("""
### Knowledge Areas

🧠 Artificial Intelligence

📊 Machine Learning

💬 Natural Language Processing
""")


# CHATBOT PAGE
if page == "Chatbot":

    st.markdown(
        '<div class="main-title">'
        'Hello! Welcome to QueryMate AI 👋'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Your intelligent assistant for AI, ML and NLP.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("💡 Suggested Questions")

    suggestions = [
        "What is Artificial Intelligence?",
        "What is Machine Learning?",
        "What is NLP?",
        "What is Deep Learning?"
    ]

    cols = st.columns(4)

    for i, question in enumerate(suggestions):

        if cols[i].button(
            question,
            use_container_width=True
        ):
            st.session_state.pending_question = question

    st.divider()

    # DISPLAY CHAT MESSAGES
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # USER INPUT
    prompt = st.chat_input("Ask your question here...")

    if "pending_question" in st.session_state:

        prompt = st.session_state.pending_question

        del st.session_state.pending_question

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        result = bot.get_response(prompt)

        answer = result["answer"]

        response = (
            answer
            + "\n\n**Category:** "
            + result["category"]
            + "\n\n**Similarity Score:** "
            + str(result["confidence"])
            + "%"
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        save_chat(
            prompt,
            answer,
            result["category"],
            result["confidence"]
        )

        with st.chat_message("assistant"):

            st.markdown(answer)

            st.info(
                f"Category: {result['category']} | "
                f"Similarity: {result['confidence']}%"
            )

            if result["matched_question"]:

                with st.expander("View matched FAQ"):
                    st.write(result["matched_question"])

        st.session_state.last_question = prompt

    # USER FEEDBACK
    if st.session_state.last_question:

        st.divider()

        st.subheader("Was this answer helpful?")

        col1, col2 = st.columns(2)

        if col1.button("👍 Helpful"):

            save_feedback(
                st.session_state.last_question,
                "Helpful"
            )

            st.success("Thank you for your feedback!")

        if col2.button("👎 Not Helpful"):

            save_feedback(
                st.session_state.last_question,
                "Not Helpful"
            )

            st.warning("Thanks! We will improve the chatbot.")


# FAQ LIBRARY
elif page == "FAQ Library":

    st.title("📚 FAQ Knowledge Library")

    data = pd.read_csv("faq_data.csv")

    category = st.selectbox(
        "Choose a category",
        ["All"] + sorted(data["category"].unique().tolist())
    )

    if category != "All":

        data = data[data["category"] == category]

    search = st.text_input("🔍 Search FAQ questions")

    if search:

        mask = data["question"].str.contains(
            search,
            case=False,
            na=False
        )

        data = data[mask]

    st.write(f"Total questions: {len(data)}")

    for _, row in data.iterrows():

        with st.expander(row["question"]):

            st.write(row["answer"])

            st.caption("Category: " + row["category"])


# ANALYTICS DASHBOARD
elif page == "Analytics":

    st.title("📊 Analytics Dashboard")

    history = get_chat_history()

    feedback = get_feedback()

    stats = calculate_statistics(history, feedback)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Questions",
        stats["total_questions"]
    )

    col2.metric(
        "Helpful Responses",
        stats["helpful"]
    )

    col3.metric(
        "Satisfaction",
        f"{stats['satisfaction']}%"
    )

    st.divider()

    if not history.empty:

        chart = create_category_chart(history)

        if chart:
            st.plotly_chart(
                chart,
                use_container_width=True
            )

    else:

        st.info("Start chatting to see analytics.")

    if not feedback.empty:

        chart = create_feedback_chart(feedback)

        if chart:
            st.plotly_chart(
                chart,
                use_container_width=True
            )


# CHAT HISTORY
elif page == "Chat History":

    st.title("🕘 Conversation History")

    history = get_chat_history()

    if history.empty:

        st.info("No conversations available yet.")

    else:

        st.dataframe(
            history,
            use_container_width=True,
            hide_index=True
        )

        csv_data = history.to_csv(index=False)

        st.download_button(
            "📥 Download Chat History",
            data=csv_data,
            file_name="querymate_chat_history.csv",
            mime="text/csv"
        )
