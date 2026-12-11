
import plotly.express as px


def create_category_chart(data):

    if data.empty:
        return None

    counts = data["category"].value_counts().reset_index()

    counts.columns = ["Category", "Questions"]

    fig = px.bar(
        counts,
        x="Category",
        y="Questions",
        color="Category",
        text="Questions",
        title="Questions by Topic"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False
    )

    return fig


def create_feedback_chart(data):

    if data.empty:
        return None

    counts = data["feedback"].value_counts().reset_index()

    counts.columns = ["Feedback", "Count"]

    fig = px.pie(
        counts,
        names="Feedback",
        values="Count",
        title="User Feedback Analysis",
        hole=0.45
    )

    return fig


def calculate_statistics(history, feedback):

    total_questions = len(history)

    total_feedback = len(feedback)

    helpful = 0

    if not feedback.empty:
        helpful = len(
            feedback[feedback["feedback"] == "Helpful"]
        )

    satisfaction = (
        (helpful / total_feedback) * 100
        if total_feedback > 0 else 0
    )

    return {
        "total_questions": total_questions,
        "total_feedback": total_feedback,
        "helpful": helpful,
        "satisfaction": round(satisfaction, 2)
    }
