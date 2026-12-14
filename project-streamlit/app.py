"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""
import streamlit as st

# ---------- 1. Page setup ----------
# TODO: your app's name and an emoji
st.set_page_config(page_title="My Project", page_icon="🚀")


# ---------- 2. Memory (session_state) ----------
# Everything your app must REMEMBER between clicks goes here.
# (Remember: every click reruns this whole file from the top.)
# TODO: add what your app needs, e.g. st.session_state.score = 0
if "entries" not in st.session_state:
    st.session_state.entries = []


# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("About")
    st.write("TODO: one line about your app, and your name")


# ---------- 4. Title ----------
st.title("🚀 My Project")
st.caption("TODO: say in one sentence what your app does")


# ---------- 5. Inputs ----------
# TODO: replace with your inputs (text_input, number_input, selectbox, slider...)
text = st.text_input("Type something")


# ---------- 6. Action + logic ----------
# TODO: replace with what should happen when the user clicks
if st.button("Add"):
    if text:
        st.session_state.entries.append(text)
        st.success(f"Added: {text}")
    else:
        st.warning("Please type something first.")


# ---------- 7. Output ----------
# TODO: show your results: st.write, st.metric, st.table, st.bar_chart...
st.subheader("Your items")
if st.session_state.entries:
    for number, item in enumerate(st.session_state.entries, start=1):
        st.write(f"{number}. {item}")
else:
    st.info("Nothing yet. Add something above!")
import streamlit as st
import pandas as pd

# Page setup
st.set_page_config(
    page_title="Student Marks Manager",
    page_icon="📚",
    layout="centered"
)

# Title
st.title("📚 Student Marks Management System")
st.write("Enter student details and marks below.")

# Student details
st.subheader("Student Information")

name = st.text_input("Student Name")
roll_no = st.text_input("Roll Number")

# Marks input
st.subheader("Enter Subject Marks")

maths = st.number_input("Mathematics", min_value=0, max_value=100, value=0)
physics = st.number_input("Physics", min_value=0, max_value=100, value=0)
chemistry = st.number_input("Chemistry", min_value=0, max_value=100, value=0)

# Calculate button
if st.button("Calculate Results"):

    if name.strip() == "" or roll_no.strip() == "":
        st.warning("Please enter student name and roll number.")

    else:
        total = maths + physics + chemistry
        average = total / 3

        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "F"

        result = "PASS" if min(maths, physics, chemistry) >= 35 else "FAIL"

        st.divider()
        st.subheader("Student Result")

        st.write("**Student Name:**", name)
        st.write("**Roll Number:**", roll_no)

        st.metric("Total Marks", f"{total}/300")
        st.metric("Average Marks", f"{average:.2f}")
        st.metric("Grade", grade)

        if result == "PASS":
            st.success("Result: PASS 🎉")
        else:
            st.error("Result: FAIL")

        # Chart
        st.subheader("Marks Chart")

        chart_data = pd.DataFrame({
            "Subject": ["Maths", "Physics", "Chemistry"],
            "Marks": [maths, physics, chemistry]
        })

        st.bar_chart(chart_data, x="Subject", y="Marks")

        # Download result
        csv = chart_data.to_csv(index=False)

        st.download_button(
            "Download Marks",
            data=csv,
            file_name="student_marks.csv",
            mime="text/csv"
        )