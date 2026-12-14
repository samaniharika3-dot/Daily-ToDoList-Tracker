
import streamlit as st
from classes import TodoList

if "todo" not in st.session_state:
    st.session_state.todo = TodoList()

todo = st.session_state.todo

st.title("🌸 Daily ToDoList")
st.write("Make today count, one task at a time! ✨")

st.subheader("Choose your task status")

status = st.radio(
    "Select status",
    ["All", "Pending", "Completed"]
)

st.subheader("📚 Daily Routine of a Student")

# Display daily tasks
for i, task in enumerate(todo.tasks):

    if status == "All":
        show_task = True
    elif status == "Pending":
        show_task = not task["done"]
    else:
        show_task = task["done"]

    if show_task:

        completed = st.checkbox(
            task["task"],
            value=task["done"],
            key="task_" + str(i)
        )

        if completed != task["done"]:
            todo.update_task(i, completed)

        # Edit existing task
        edited_task = st.text_input(
            "Edit task",
            value=task["task"],
            key="edit_" + str(i)
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Update Task", key="update_" + str(i)):
                if edited_task.strip() != "":
                    todo.edit_task(i, edited_task.strip())
                    st.success("Task updated successfully!")
                else:
                    st.warning("Task cannot be empty.")

        with col2:
            if st.button("Delete Task", key="delete_" + str(i)):
                todo.delete_task(i)
                st.success("Task deleted successfully!")
                st.rerun()

# Add new task
st.subheader("➕ Add a New Task")

new_task = st.text_input("Enter your task")

if st.button("Add Task"):
    if new_task.strip() != "":
        todo.add_task(new_task.strip())
        st.success("Task added successfully!")
        st.rerun()
    else:
        st.warning("Please enter a task.")

# Calculate progress
total = len(todo.tasks)
completed = 0

for task in todo.tasks:
    if task["done"]:
        completed = completed + 1

remaining = total - completed

if total > 0:
    percentage = int((completed / total) * 100)
else:
    percentage = 0

# Display progress
st.subheader("🎯 Your Daily Progress")

st.progress(percentage / 100)

st.header(str(percentage) + "% Completed")
st.write(str(100 - percentage) + "% Remaining")

if percentage == 100 and total > 0:
    st.success("🌟 Amazing! You completed all your tasks!")
elif percentage >= 50:
    st.success("🌟 Hey! You are halfway there. Keep going!")
else:
    st.info("🌸 Keep going! Every small step counts.")

# Display task details
st.write("### Total Tasks:", total)
st.write("### Completed:", completed)
st.write("### Remaining:", remaining)

# Delete completed tasks
if st.button("Delete Completed Tasks"):
    i = 0

    while i < len(todo.tasks):
        if todo.tasks[i]["done"]:
            todo.delete_task(i)
        else:
            i = i + 1

    st.success("Completed tasks deleted!")
    st.rerun()
