import streamlit as st
from datetime import date


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="TaskFlow",
    page_icon="✅",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

.block-container {
    padding-top: 2rem;
}

.task-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    margin-bottom: 12px;
    border: 1px solid #eeeeee;
}

.task-title {
    font-size: 18px;
    font-weight: 600;
}

.task-meta {
    color: #777777;
    font-size: 13px;
    margin-top: 5px;
}

.high {
    color: #dc2626;
    font-weight: bold;
}

.medium {
    color: #b45309;
    font-weight: bold;
}

.low {
    color: #15803d;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# --------------------------------------------------
# LOGIN
# --------------------------------------------------

if not st.session_state.logged_in:

    st.title("✅ TaskFlow")

    st.subheader("Login")

    st.write("Organize your tasks easily 🚀")

    username = st.text_input(
        "Enter your name",
        placeholder="Your name"
    )

    if st.button("Login", type="primary"):

        if username.strip() == "":
            st.warning("Please enter your name.")

        else:
            st.session_state.username = username
            st.session_state.logged_in = True
            st.rerun()

    st.stop()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("✅ TaskFlow")

    st.write(
        f"Welcome, **{st.session_state.username}** 👋"
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "📋 All Tasks",
            "➕ Add Task",
            "📊 Dashboard"
        ]
    )

    st.divider()

    if st.button("🚪 Logout"):

        st.session_state.logged_in = False
        st.session_state.username = ""

        st.rerun()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("My Tasks")

st.write(
    f"Welcome back, {st.session_state.username} 👋"
)

st.caption(
    date.today().strftime("%A, %d %B %Y")
)


# --------------------------------------------------
# DASHBOARD STATISTICS
# --------------------------------------------------

total = len(st.session_state.tasks)

completed = len([
    task for task in st.session_state.tasks
    if task["completed"]
])

pending = total - completed

if total > 0:
    progress = completed / total
else:
    progress = 0


col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "📋 Total Tasks",
        total
    )

with col2:
    st.metric(
        "⏳ Pending",
        pending
    )

with col3:
    st.metric(
        "✅ Completed",
        completed
    )


st.divider()


# --------------------------------------------------
# PROGRESS
# --------------------------------------------------

st.subheader("Today's Progress")

st.progress(progress)

st.write(
    f"{completed} of {total} tasks completed "
    f"({int(progress * 100)}%)"
)


# --------------------------------------------------
# ADD TASK
# --------------------------------------------------

if page == "➕ Add Task":

    st.divider()

    st.subheader("➕ Add New Task")

    task_title = st.text_input(
        "Task",
        placeholder="What do you need to do?"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        due_date = st.date_input(
            "Due Date",
            value=date.today()
        )

    with col2:

        category = st.selectbox(
            "Category",
            [
                "College",
                "Assignment",
                "Personal",
                "Exam"
            ]
        )

    with col3:

        priority = st.selectbox(
            "Priority",
            [
                "Low",
                "Medium",
                "High"
            ]
        )

    if st.button(
        "➕ Add Task",
        type="primary"
    ):

        if task_title.strip() == "":
            st.warning("Please enter a task.")

        else:

            new_task = {

                "title": task_title,

                "date": due_date,

                "category": category,

                "priority": priority,

                "completed": False

            }

            st.session_state.tasks.append(
                new_task
            )

            st.success(
                "Task added successfully! 🎉"
            )

            st.rerun()


# --------------------------------------------------
# ALL TASKS
# --------------------------------------------------

if page == "📋 All Tasks":

    st.divider()

    st.subheader("📋 My Tasks")

    search = st.text_input(
        "🔍 Search tasks",
        placeholder="Search by task name..."
    )

    filter_option = st.selectbox(
        "Filter",
        [
            "All",
            "Pending",
            "Completed"
        ]
    )


    filtered_tasks = []

    for index, task in enumerate(
        st.session_state.tasks
    ):

        # Search

        if search.lower() not in task["title"].lower():
            continue


        # Filter

        if (
            filter_option == "Pending"
            and task["completed"]
        ):
            continue

        if (
            filter_option == "Completed"
            and not task["completed"]
        ):
            continue


        filtered_tasks.append(
            (index, task)
        )


    # No tasks

    if len(filtered_tasks) == 0:

        st.info(
            "🎉 No tasks found. Add your first task!"
        )


    # Display tasks

    for index, task in filtered_tasks:

        with st.container(border=True):

            col1, col2, col3 = st.columns(
                [0.08, 0.72, 0.20]
            )


            # Checkbox

            with col1:

                completed_value = st.checkbox(
                    "Done",
                    value=task["completed"],
                    key=f"complete_{index}",
                    label_visibility="collapsed"
                )


                if completed_value != task["completed"]:

                    st.session_state.tasks[index][
                        "completed"
                    ] = completed_value

                    st.rerun()


            # Task information

            with col2:

                if task["completed"]:

                    st.markdown(
                        f"### ~~{task['title']}~~"
                    )

                else:

                    st.markdown(
                        f"### {task['title']}"
                    )


                st.caption(
                    f"📅 {task['date']}   |   "
                    f"📚 {task['category']}   |   "
                    f"🎯 {task['priority']} Priority"
                )


            # Delete

            with col3:

                if st.button(
                    "🗑️ Delete",
                    key=f"delete_{index}"
                ):

                    st.session_state.tasks.pop(
                        index
                    )

                    st.rerun()


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "📊 Dashboard":

    st.divider()

    st.subheader("📊 Productivity Dashboard")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total Tasks",
            total
        )

        st.metric(
            "Completed Tasks",
            completed
        )

    with col2:

        st.metric(
            "Pending Tasks",
            pending
        )

        st.metric(
            "Completion Rate",
            f"{int(progress * 100)}%"
        )


    st.divider()

    st.subheader("Task Categories")

    categories = {}

    for task in st.session_state.tasks:

        category = task["category"]

        categories[category] = (
            categories.get(category, 0) + 1
        )


    if categories:

        st.bar_chart(categories)

    else:

        st.info(
            "Add some tasks to see your productivity chart."
        )