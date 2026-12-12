import streamlit as st
import pandas as pd
import time
from datetime import date, timedelta
from html import escape

from ai_engine import generate_weekly_plan
from study_assistant import get_study_answer
from ml_model import predict_risk

from database import (
    init_db,
    add_subject,
    get_subjects,
    delete_subject,
    add_study_session,
    get_study_sessions,
    get_total_study_hours,
    get_today_study_hours,
    get_weekly_study_hours,
    get_subject_wise_hours,
    get_daily_study_hours,
    get_sessions_by_subject,
    add_completed_timer_session
)


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="AI Study Planner",
    page_icon="📚",
    layout="wide"
)

init_db()



# =========================================
# PROFESSIONAL LAVENDER PURPLE THEME
# =========================================

st.markdown("""
<style>
.stApp {
    background: #F7F6FC !important;
    color: #292544 !important;
}

/* Headings */
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {
    color: #392B83 !important;
    font-weight: 700 !important;
}

.stApp p, .stApp label, .stApp li {
    color: #292544 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #EFECFF !important;
    border-right: 1px solid #DED9F5;
}

[data-testid="stSidebar"] * {
    color: #302A54 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: white !important;
    border: 1px solid #E2DDF5 !important;
    border-radius: 15px !important;
    padding: 20px !important;
    box-shadow: 0 3px 12px rgba(75,55,140,.08);
}

[data-testid="stMetricLabel"] {
    color: #625B80 !important;
}

[data-testid="stMetricValue"] {
    color: #392B83 !important;
    font-weight: 700 !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTextArea textarea {
    background: white !important;
    color: #292544 !important;
    -webkit-text-fill-color: #292544 !important;
    border: 1px solid #C9C1E8 !important;
    border-radius: 9px !important;
}

/* Select boxes */
[data-baseweb="select"] > div {
    background: white !important;
}

[data-baseweb="select"] input {
    color: #292544 !important;
    -webkit-text-fill-color: #292544 !important;
}

/* Calendar */
[data-baseweb="popover"] {
    z-index: 999999 !important;
}

[data-baseweb="calendar"] {
    background: white !important;
}

[data-baseweb="calendar"] * {
    color: #292544 !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    background: #5949C8 !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
    font-weight: 600 !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #40329E !important;
    color: white !important;
}

/* Alerts */
[data-testid="stAlert"][kind="info"] {
    background: #E9F1FF !important;
}
[data-testid="stAlert"][kind="info"] * {
    color: #174A80 !important;
}

[data-testid="stAlert"][kind="success"] {
    background: #E4F6EA !important;
}
[data-testid="stAlert"][kind="success"] * {
    color: #176438 !important;
}

[data-testid="stAlert"][kind="warning"] {
    background: #FFF4D9 !important;
}
[data-testid="stAlert"][kind="warning"] * {
    color: #805000 !important;
}

[data-testid="stAlert"][kind="error"] {
    background: #FCE8E8 !important;
}
[data-testid="stAlert"][kind="error"] * {
    color: #991B1B !important;
}

/* Progress bar */
.stProgress > div {
    background: #E4DFF8 !important;
    border-radius: 20px !important;
}
.stProgress > div > div > div {
    background: #6755D9 !important;
}

/* Tables */
[data-testid="stDataFrame"] {
    background: white !important;
    border-radius: 10px !important;
}

/* Forms */
[data-testid="stForm"] {
    background: white !important;
    border: 1px solid #E2DDF5 !important;
    border-radius: 12px !important;
    padding: 20px !important;
}

/* Dividers */
hr {
    border-color: #DED9F0 !important;
}
</style>
""", unsafe_allow_html=True)


# =========================================
# SIDEBAR NAVIGATION
# =========================================

st.sidebar.title("📚 AI Study Planner")

pages = [
    "Dashboard",
    "My Subjects",
    "My Timetable",
    "Progress Tracker",
    "Study Analytics",
    "AI Recommendations",
    "AI Study Assistant",
    "Study Timer",
    "AI Weekly Planner",
    "Notifications"
]

page = st.sidebar.radio(
    "Navigation",
    pages
)


# =========================================
# COMMON DATA
# =========================================

subjects = get_subjects()
sessions = get_study_sessions()

subject_names = [subject[1] for subject in subjects]



# =========================================
# DASHBOARD - PROFESSIONAL DESIGN
# =========================================

if page == "Dashboard":

    st.markdown("""
    <div style="
        background: linear-gradient(120deg,#5141B8,#8978E8);
        padding:30px;
        border-radius:18px;
        margin-bottom:25px;
    ">
        <h1 style="color:white !important;">
            📚 Welcome to AI Study Planner!
        </h1>
        <p style="color:white !important;font-size:17px;">
            Plan smarter, study better and achieve your academic goals.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Statistics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "📖 Total Study Hours",
            f"{get_total_study_hours():.2f} hrs"
        )

    with col2:
        st.metric(
            "📅 Today's Study Hours",
            f"{get_today_study_hours():.2f} hrs"
        )

    with col3:
        st.metric(
            "📊 Weekly Study Hours",
            f"{get_weekly_study_hours():.2f} hrs"
        )

    st.divider()

    # Subject overview
    st.subheader("📚 Your Subjects")

    subjects = get_subjects()

    if subjects:

        subject_data = []

        for subject in subjects:
            subject_data.append({
                "Subject": subject[1],
                "Exam Date": subject[2],
                "Difficulty": subject[3],
                "Target Hours": subject[4]
            })

        st.dataframe(
            pd.DataFrame(subject_data),
            use_container_width=True,
            hide_index=True
        )

        st.info(
            f"📚 You currently have {len(subjects)} subjects registered."
        )

    else:
        st.warning(
            "No subjects added yet. Visit My Subjects to get started."
        )

    st.divider()

    # Recent sessions
    st.subheader("🕒 Recent Study Sessions")

    sessions = get_study_sessions()

    if sessions:

        recent_df = pd.DataFrame(
            sessions,
            columns=[
                "ID",
                "Subject",
                "Date",
                "Hours",
                "Topics"
            ]
        )

        st.dataframe(
            recent_df.tail(5),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "Your study history will appear here after recording sessions."
        )

    st.divider()

    # Quick tips
    st.subheader("💡 Daily Study Motivation")

    st.markdown("""
    <div style="
        background:#EEEAFE;
        border-left:5px solid #6755D9;
        padding:20px;
        border-radius:12px;
    ">
        <h3 style="color:#392B83 !important;">
            Small Steps, Big Achievements! 🌟
        </h3>
        <p style="color:#292544 !important;">
            Consistency is more important than studying for long hours.
            Set your daily target, focus on one subject at a time,
            and track your progress every day.
        </p>
    </div>
    """, unsafe_allow_html=True)

# =========================================
# MY SUBJECTS
# =========================================

elif page == "My Subjects":

    st.title("📚 My Subjects")

    st.subheader("➕ Add New Subject")

    with st.form("add_subject_form"):

        name = st.text_input("Subject Name")

        exam_date = st.date_input(
            "Exam Date",
            value=date.today()
        )

        difficulty = st.selectbox(
            "Difficulty",
            ["Easy", "Medium", "Hard"]
        )

        target_hours = st.number_input(
            "Target Study Hours",
            min_value=1.0,
            max_value=500.0,
            value=20.0
        )

        submitted = st.form_submit_button("Add Subject")

        if submitted:

            if name.strip():

                add_subject(
                    name.strip(),
                    exam_date,
                    difficulty,
                    target_hours
                )

                st.success("Subject added successfully!")
                st.rerun()

            else:
                st.error("Please enter a subject name.")

    st.divider()

    st.subheader("📖 Existing Subjects")

    subjects = get_subjects()

    if subjects:

        for subject in subjects:

            col1, col2 = st.columns([4, 1])

            with col1:
                st.write(f"**{subject[1]}**")
                st.caption(
                    f"Exam: {subject[2]} | "
                    f"Difficulty: {subject[3]} | "
                    f"Target: {subject[4]} hours"
                )

            with col2:

                if st.button(
                    "Delete",
                    key=f"delete_{subject[0]}"
                ):

                    delete_subject(subject[0])
                    st.success("Subject deleted.")
                    st.rerun()

    else:
        st.info("No subjects added yet.")


# =========================================
# MY TIMETABLE
# =========================================

elif page == "My Timetable":

    st.title("🗓️ My Timetable")

    subjects = get_subjects()
    subject_names = [subject[1] for subject in subjects]

    if not subject_names:

        st.warning("Please add subjects first.")

    else:

        st.subheader("➕ Record Study Session")

        with st.form("study_session_form"):

            selected_subject = st.selectbox(
                "Select Subject",
                subject_names
            )

            study_date = st.date_input(
                "Study Date",
                value=date.today()
            )

            hours = st.number_input(
                "Study Hours",
                min_value=0.25,
                max_value=24.0,
                value=1.0,
                step=0.25
            )

            topics = st.text_area(
                "Topics Studied"
            )

            submitted = st.form_submit_button(
                "Save Study Session"
            )

            if submitted:

                add_study_session(
                    selected_subject,
                    study_date,
                    hours,
                    topics
                )

                st.success("Study session saved!")
                st.rerun()

        st.divider()

        st.subheader("📋 Study History")

        sessions = get_study_sessions()

        if sessions:

            df = pd.DataFrame(
                sessions,
                columns=[
                    "ID",
                    "Subject",
                    "Date",
                    "Hours",
                    "Topics"
                ]
            )

            st.dataframe(
                df,
                use_container_width=True
            )

        else:
            st.info("No study sessions recorded yet.")
    
# =========================================
# SECTION 3 - PROGRESS TRACKER (ML RISK PREDICTION)
# =========================================

elif page == "Progress Tracker":

    st.title("📊 Progress Tracker")
    st.caption("Track your preparation and predict exam study risk.")

    subjects = get_subjects()
    sessions = get_study_sessions()

    if subjects:

        st.subheader("📚 Subject-wise Progress")

        for subject in subjects:

            subject_id = subject[0]
            subject_name = subject[1]
            exam_date = date.fromisoformat(str(subject[2]))
            difficulty = subject[3]
            target_hours = float(subject[4])

            # Calculate completed study hours
            study_hours = sum(
                float(session[3])
                for session in sessions
                if session[1] == subject_name
            )

            # Calculate remaining hours
            remaining_hours = max(
                target_hours - study_hours,
                0
            )

            # Calculate completion percentage
            completion = min(
                (study_hours / target_hours) * 100,
                100
            ) if target_hours > 0 else 0

            # Calculate days remaining
            days_left = (exam_date - date.today()).days

            st.divider()

            st.subheader(f"📖 {subject_name}")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Target Hours",
                    f"{target_hours:.1f}"
                )

            with col2:
                st.metric(
                    "Completed Hours",
                    f"{study_hours:.1f}"
                )

            with col3:
                st.metric(
                    "Remaining Hours",
                    f"{remaining_hours:.1f}"
                )

            # Progress bar
            st.write("Study Completion")

            st.progress(
                min(completion / 100, 1.0)
            )

            st.write(
                f"**{completion:.1f}% Completed**"
            )

            st.write(
                f"📅 Exam Date: {exam_date}"
            )

            st.write(
                f"⏳ Days Remaining: {days_left}"
            )

            # ML Risk Prediction
            risk = predict_risk(
                days_left,
                completion,
                study_hours,
                difficulty
            )

            st.subheader("🤖 ML Study Risk Prediction")

            if isinstance(risk, str):

                risk_level = risk

            else:

                risk_level = str(risk)

            if "high" in risk_level.lower():
                st.error(
                    f"⚠️ {risk_level}"
                )

            elif "medium" in risk_level.lower():

                st.warning(
                    f"⚡ Medium Risk: {risk_level}"
                )

            else:

                st.success(
                    f"✅ Low Risk: {risk_level}"
                )

    else:

        st.info(
            "Please add subjects to view your study progress."
        )

# =========================================
# SECTION 4 - STUDY ANALYTICS
# =========================================

elif page == "Study Analytics":

    st.title("📈 Study Analytics")

    st.caption(
        "Analyze your study habits and performance."
    )

    sessions = get_study_sessions()

    if sessions:

        df = pd.DataFrame(
            sessions,
            columns=[
                "ID",
                "Subject",
                "Date",
                "Hours",
                "Topics"
            ]
        )

        # Convert data types
        df["Hours"] = pd.to_numeric(
            df["Hours"],
            errors="coerce"
        ).fillna(0)

        df["Date"] = pd.to_datetime(
            df["Date"]
        )

        # Overall Statistics
        st.subheader("📊 Overall Statistics")

        total_hours = df["Hours"].sum()

        total_sessions = len(df)

        average_hours = df.groupby(
            "Date"
        )["Hours"].sum().mean()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Study Hours",
                f"{total_hours:.2f}"
            )

        with col2:
            st.metric(
                "Study Sessions",
                total_sessions
            )

        with col3:
            st.metric(
                "Average Daily Hours",
                f"{average_hours:.2f}"
            )

        st.divider()

        # Daily Study Hours
        st.subheader("📅 Daily Study Hours")

        daily_hours = df.groupby(
            df["Date"].dt.date
        )["Hours"].sum()

        st.bar_chart(daily_hours)

        st.divider()

        # Subject-wise Study Hours
        st.subheader("📚 Subject-wise Study Hours")

        subject_hours = df.groupby(
            "Subject"
        )["Hours"].sum()

        st.bar_chart(subject_hours)

        st.divider()

        # Study Performance Comparison
        st.subheader("📊 Study Performance Comparison")

        comparison = df.groupby(
            "Subject"
        ).agg(
            Total_Hours=("Hours", "sum"),
            Total_Sessions=("ID", "count")
        )

        st.dataframe(
            comparison,
            use_container_width=True
        )

        st.divider()

        # Recent Study Sessions
        st.subheader("🕒 Recent Study Sessions")

        recent_sessions = df.sort_values(
            "Date",
            ascending=False
        )

        st.dataframe(
            recent_sessions,
            use_container_width=True
        )

    else:

        st.info(
            "No study data available. Record study sessions first."
        )

# =========================================
# SECTION 5 - AI STUDY ASSISTANT
# =========================================

elif page == "AI Study Assistant":

    st.title("🤖 AI Study Assistant")

    st.caption(
        "Your personal AI-powered learning assistant."
    )

    subjects = get_subjects()

    subject_names = [
        subject[1] for subject in subjects
    ]

    if subject_names:

        selected_subject = st.selectbox(
            "Select Your Subject",
            subject_names
        )

    else:

        selected_subject = "General"

        st.info(
            "No subjects added. You can still ask general questions."
        )

    st.divider()

    st.subheader("💬 Ask Your Doubt")

    question = st.text_area(
        "Enter your question",
        placeholder="Example: Explain Machine Learning in simple words..."
    )

    if st.button("Get AI Answer"):

        if question.strip():

            with st.spinner(
                "AI is preparing your answer..."
            ):

                try:

                    answer = get_study_answer(
                        question.strip()
                    )

                    st.success("Answer Generated!")

                    st.markdown("### 📖 AI Explanation")

                    st.write(answer)

                except Exception as e:

                    st.error(
                        f"Unable to generate answer: {e}"
                    )

        else:

            st.warning(
                "Please enter a question first."
            )

    st.divider()

    st.subheader("💡 Study Tips")

    tips = [
        "Study difficult topics when your mind is fresh.",
        "Practice problems instead of only reading theory.",
        "Take short breaks between study sessions.",
        "Revise previously learned topics regularly.",
        "Record your daily study progress."
    ]

    for tip in tips:

        st.write(f"✅ {tip}")

# =========================================
# SECTION 6 - AI WEEKLY STUDY PLANNER
# =========================================

elif page == "AI Weekly Planner":

    st.title("🗓️ AI Weekly Study Planner")

    st.caption(
        "Generate personalized weekly study plans using AI."
    )

    subjects = get_subjects()

    if subjects:

        st.subheader("📚 Your Subjects")

        for subject in subjects:

            st.write(
                f"📖 {subject[1]} - "
                f"Exam: {subject[2]} | "
                f"Difficulty: {subject[3]}"
            )

        st.divider()

        st.subheader("🤖 Generate Weekly Study Plan")

        col1, col2 = st.columns(2)

        with col1:

            study_hours = st.number_input(
                "Daily Study Hours",
                min_value=1,
                max_value=12,
                value=3
            )

        with col2:

            start_date = st.date_input(
                "Plan Starting Date",
                value=date.today()
            )

        if st.button("✨ Generate AI Weekly Plan"):

            with st.spinner(
                "AI is preparing your weekly study plan..."
            ):

                try:

                    plan = generate_weekly_plan(
                        subjects,
                        study_hours
                    )

                    st.session_state.weekly_plan = plan

                except Exception as e:

                    st.error(
                        f"Unable to generate plan: {e}"
                    )

        if "weekly_plan" in st.session_state:

            st.divider()

            st.subheader("📅 Your AI-Generated Study Plan")

            st.markdown(
                st.session_state.weekly_plan
                if isinstance(
                    st.session_state.weekly_plan,
                    str
                )
                else str(
                    st.session_state.weekly_plan
                )
            )

    else:

        st.warning(
            "Please add subjects before generating your study plan."
        )

# =========================================
# SECTION 7 - NOTIFICATIONS & EXAM REMINDERS
# =========================================

elif page == "Notifications":

    st.title("🔔 Notifications & Exam Reminders")

    st.caption(
        "Stay updated with your upcoming examinations and study progress."
    )

    subjects = get_subjects()
    sessions = get_study_sessions()

    if subjects:

        st.subheader("📅 Upcoming Examinations")

        today = date.today()

        upcoming_subjects = []

        for subject in subjects:

            subject_name = subject[1]
            exam_date = date.fromisoformat(str(subject[2]))

            days_left = (exam_date - today).days

            if days_left >= 0:

                upcoming_subjects.append(
                    (subject_name, exam_date, days_left)
                )

        upcoming_subjects.sort(
            key=lambda x: x[1]
        )

        if upcoming_subjects:

            for name, exam_date, days_left in upcoming_subjects:

                if days_left == 0:

                    st.error(
                        f"🚨 {name}: Your exam is today!"
                    )

                elif days_left <= 7:

                    st.warning(
                        f"⚠️ {name}: Exam in {days_left} days!"
                    )

                else:

                    st.info(
                        f"📚 {name}: Exam in {days_left} days."
                    )

        else:

            st.success(
                "No upcoming examinations."
            )

        st.divider()

        # Study Recommendations
        st.subheader("💡 Study Recommendations")

        for subject in subjects:

            subject_name = subject[1]
            target_hours = float(subject[4])

            exam_date = date.fromisoformat(
                str(subject[2])
            )

            days_left = (
                exam_date - today
            ).days

            completed_hours = sum(
                float(session[3])
                for session in sessions
                if session[1] == subject_name
            )

            progress = min(
                completed_hours / target_hours * 100,
                100
            ) if target_hours > 0 else 0

            if days_left < 0:

                st.error(
                    f"📌 {subject_name}: Exam date has passed."
                )

            elif progress < 50 and days_left <= 7:

                st.error(
                    f"🚨 {subject_name}: Focus more on this subject. "
                    f"Only {progress:.1f}% of your target is completed."
                )

            elif progress < 75:

                st.warning(
                    f"⚡ {subject_name}: Continue studying regularly. "
                    f"Progress: {progress:.1f}%"
                )

            else:

                st.success(
                    f"✅ {subject_name}: Good progress! "
                    f"Progress: {progress:.1f}%"
                )

    else:

        st.info(
            "Add subjects to receive exam reminders and recommendations."
        )


# =========================================
# SECTION 8 - STUDY TIMER
# =========================================

elif page == "Study Timer":

    st.title("⏱️ Study Timer")

    st.caption(
        "Focus on your studies, take breaks and automatically "
        "record your completed study sessions."
    )

    subjects = get_subjects()

    subject_names = [
        subject[1] for subject in subjects
    ]

    if not subject_names:
        subject_names = ["General"]

    st.subheader("⚙️ Timer Settings")

    col1, col2 = st.columns(2)

    with col1:

        selected_subject = st.selectbox(
            "Select Subject",
            subject_names,
            key="timer_subject_select"
        )

        focus_minutes = st.number_input(
            "Focus Duration (Minutes)",
            min_value=1,
            max_value=180,
            value=25,
            key="timer_focus_setting"
        )

    with col2:

        break_minutes = st.number_input(
            "Break Duration (Minutes)",
            min_value=1,
            max_value=60,
            value=5,
            key="timer_break_setting"
        )

    timer_mode = st.radio(
        "Choose Timer Mode",
        ["Focus", "Break"],
        horizontal=True,
        key="timer_mode_select"
    )

    # Initialize timer states

    if "timer_running" not in st.session_state:
        st.session_state.timer_running = False

    if "timer_end_time" not in st.session_state:
        st.session_state.timer_end_time = None

    if "timer_remaining" not in st.session_state:
        st.session_state.timer_remaining = 0

    if "timer_saved" not in st.session_state:
        st.session_state.timer_saved = False

    if "timer_subject" not in st.session_state:
        st.session_state.timer_subject = "General"

    if "timer_focus_minutes" not in st.session_state:
        st.session_state.timer_focus_minutes = 25

    if "timer_active_mode" not in st.session_state:
        st.session_state.timer_active_mode = "Focus"

    st.divider()

    st.subheader("🎯 Your Timer")

    @st.fragment(run_every="1s")
    def timer_display():

        # Calculate remaining time

        if st.session_state.timer_running:

            remaining = max(
                0,
                int(
                    st.session_state.timer_end_time
                    - time.time()
                    + 0.999
                )
            )

            st.session_state.timer_remaining = remaining

        else:

            remaining = st.session_state.timer_remaining

        # Timer completed

        if (
            st.session_state.timer_running
            and remaining <= 0
        ):

            st.session_state.timer_running = False

            if (
                st.session_state.timer_active_mode == "Focus"
                and not st.session_state.timer_saved
            ):

                add_completed_timer_session(
                    st.session_state.timer_subject,
                    date.today(),
                    st.session_state.timer_focus_minutes
                )

                st.session_state.timer_saved = True

                st.success(
                    "🎉 Focus session completed! "
                    "Your study hours have been saved."
                )

            elif st.session_state.timer_active_mode == "Break":

                st.success(
                    "☕ Break completed! Time to study again."
                )

        # Display countdown

        minutes, seconds = divmod(
            remaining,
            60
        )

        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #6554C0, #8978E8);
                padding: 35px;
                border-radius: 20px;
                text-align: center;
                color: white;
                margin: 15px 0;
            ">
                <h2 style="color:white;">
                    {'📚 FOCUS TIME' if st.session_state.timer_active_mode == 'Focus' else '☕ BREAK TIME'}
                </h2>
                <h1 style="
                    color:white;
                    font-size:65px;
                    margin:15px;
                ">
                    {minutes:02d}:{seconds:02d}
                </h1>
                <p style="color:white;">
                    {st.session_state.timer_subject}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Progress bar

        total_seconds = (
            st.session_state.timer_focus_minutes * 60
            if st.session_state.timer_active_mode == "Focus"
            else break_minutes * 60
        )

        if total_seconds > 0:

            progress = (
                1 - remaining / total_seconds
            )

            st.progress(
                min(max(progress, 0.0), 1.0)
            )

        col1, col2, col3 = st.columns(3)

        with col1:

            if st.button(
                "▶ Start",
                use_container_width=True,
                disabled=st.session_state.timer_running
            ):

                if st.session_state.timer_remaining <= 0:

                    if timer_mode == "Focus":
                        duration = int(focus_minutes)
                    else:
                        duration = int(break_minutes)

                    st.session_state.timer_remaining = (
                        duration * 60
                    )

                    st.session_state.timer_saved = False

                st.session_state.timer_subject = selected_subject

                st.session_state.timer_focus_minutes = int(
                    focus_minutes
                )

                st.session_state.timer_active_mode = timer_mode

                st.session_state.timer_end_time = (
                    time.time()
                    + st.session_state.timer_remaining
                )

                st.session_state.timer_running = True

                st.rerun()

        with col2:

            if st.button(
                "⏸ Pause",
                use_container_width=True,
                disabled=not st.session_state.timer_running
            ):

                st.session_state.timer_remaining = max(
                    0,
                    int(
                        st.session_state.timer_end_time
                        - time.time()
                        + 0.999
                    )
                )

                st.session_state.timer_running = False

                st.rerun()

        with col3:

            if st.button(
                "🔄 Reset",
                use_container_width=True
            ):

                st.session_state.timer_running = False

                st.session_state.timer_end_time = None

                st.session_state.timer_remaining = 0

                st.session_state.timer_saved = False

                st.rerun()

    timer_display()

    st.divider()

    st.subheader("💡 Timer Instructions")

    st.write("1. Select the subject you want to study.")

    st.write("2. Choose your focus and break durations.")

    st.write("3. Select Focus or Break mode.")

    st.write("4. Press Start to begin your timer.")

    st.write("5. Completed focus sessions are automatically saved.")

    st.info(
        "Note: Only completed focus sessions are added "
        "to your study records. Break sessions are not counted."
    )

# =========================================
# SECTION 7 - AI RECOMMENDATIONS
# =========================================

elif page == "AI Recommendations":

    st.title("🤖 AI Study Recommendations")

    st.caption(
        "Personalized recommendations based on your exams, "
        "study progress and subject difficulty."
    )

    subjects = get_subjects()
    sessions = get_study_sessions()

    if subjects:

        today = date.today()

        st.subheader("📌 Your Priority Subjects")

        recommendations = []

        for subject in subjects:

            subject_name = subject[1]
            exam_date = date.fromisoformat(str(subject[2]))
            difficulty = subject[3]
            target_hours = float(subject[4])

            completed_hours = sum(
                float(session[3])
                for session in sessions
                if session[1] == subject_name
            )

            remaining_hours = max(
                target_hours - completed_hours,
                0
            )

            progress = (
                min(completed_hours / target_hours * 100, 100)
                if target_hours > 0 else 0
            )

            days_left = (exam_date - today).days

            if days_left < 0:
                priority = "Exam date passed"
                score = 0

            else:
                score = 0

                if days_left <= 7:
                    score += 50
                elif days_left <= 15:
                    score += 35
                elif days_left <= 30:
                    score += 20

                if difficulty == "Hard":
                    score += 30
                elif difficulty == "Medium":
                    score += 20

                if progress < 25:
                    score += 30
                elif progress < 50:
                    score += 20
                elif progress < 75:
                    score += 10

                priority = (
                    "High" if score >= 70
                    else "Medium" if score >= 40
                    else "Low"
                )

            recommendations.append({
                "subject": subject_name,
                "priority": priority,
                "days": days_left,
                "progress": progress,
                "remaining": remaining_hours,
                "difficulty": difficulty,
                "score": score
            })

        recommendations.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        for item in recommendations:

            st.divider()

            st.subheader(
                f"📚 {item['subject']}"
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Priority",
                    item["priority"]
                )

            with col2:
                st.metric(
                    "Progress",
                    f"{item['progress']:.1f}%"
                )

            with col3:
                st.metric(
                    "Days Remaining",
                    max(item["days"], 0)
                )

            if item["priority"] == "High":
                st.error(
                    "⚠️ Give this subject immediate attention."
                )

            elif item["priority"] == "Medium":
                st.warning(
                    "⚡ Maintain regular study sessions."
                )

            elif item["days"] < 0:
                st.info(
                    "The registered exam date has passed."
                )

            else:
                st.success(
                    "✅ Your preparation is progressing well."
                )

            st.write(
                f"Remaining target: "
                f"{item['remaining']:.1f} hours"
            )

            if item["days"] > 0:

                daily_hours = (
                    item["remaining"] / item["days"]
                )

                st.write(
                    f"💡 Suggested daily study time: "
                    f"{daily_hours:.2f} hours"
                )

            if item["difficulty"] == "Hard":

                st.write(
                    "📖 Recommendation: Practice difficult "
                    "problems and revise this subject regularly."
                )

            else:

                st.write(
                    "📖 Recommendation: Revise important topics "
                    "and practice questions."
                )

    else:

        st.info(
            "Add subjects to receive AI study recommendations."
        )

