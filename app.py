import streamlit as st
import pandas as pd

from student import Student
from student_manager import StudentManager

manager = StudentManager()


st.title("Student Management System")

menu = st.sidebar.selectbox(
    "Select an Option",
    [
        "Add Student",
        "View Students",
        "Delete Student",
        "Update Student",
        "Search Student"
    ]
)

# Add student

if menu == "Add Student":
    st.header("Add Student")

    student_id = st.text_input("Student ID")

    name = st.text_input("Name")
    age = st.number_input("Age")
    course = st.text_input("Course")
    st.audio_input("Audio")
    
    st.color_picker("pick colur")
    st.file_uploader("file upload")
   # st.camera_input("Camera")
    if st.button("Add"):
        student = Student(
            student_id,
            name,
            age,
            course

        )
        manager.add_student(student)
        st.success("Student added successfully")

elif menu == "View Students":
    st.header("View Students")
    students = manager.get_students()
    data = []

    for student in students:
        data.append({
            "ID": student.student_id,
            "Name": student.name,
            "Age": student.age,
            "Course": student.course
        })

    if data:
        st.dataframe(pd.DataFrame(data), use_container_width=True)
    else:
        st.warning("No students found")

elif menu == "Delete Student":
    st.header("Delete Student")
    student_id = st.text_input("Student ID")

    if st.button("Delete"):
        if manager.delete_student(student_id):
            st.success("Student deleted successfully")
        else:
            st.error("Student not found")

elif menu == "Update Student":
    st.header("Update Student")
    student_id = st.text_input("Student ID")
    name = st.text_input("New Name")
    age = st.number_input("New Age")
    course = st.text_input("New Course")

    if st.button("Update"):
        if manager.update_student(student_id, name, age, course):
            st.success("Student updated successfully")
        else:
            st.error("Student not found")

# Search student
elif menu == "Search Student":
    st.header("Search Student")
    student_id = st.text_input("Enter Student ID")

    if st.button("Search"):
        student = manager.search_student(student_id)
        if student:
            st.success("student Found")
            st.write("ID:",student.student_Id)
            st.write("name:",student.name)
            st.write("age:",student.age)
            st.write("course:",student.course)
        else:
            st.error("Student not found")
# Update sudent

elif menu == "Update Student":
    st.header("Update Student")
    student_id = st.text_input("Enter Student ID")
    student = manager.search_student(student_id)
    if student:
        name = st.text_input(
            "Name",
            student.name
        )
        age = st.number_input(
            "Age",
            student.age

        )
        course = st.text_input(
            "Course",
            student.course
        )

        if st.button ("Update"):
            manager.update_student(
                student_id,
                name,
                age,
                course
            )
            st.succcess("Student Updated")

# Delete Student
# 
elif menu == "Delete Student":
    st.header("Delete Student")

    student_id = st.text_input("Student ID")
    if st.button("Delete"):
        manager.delete_student(student_id)
        st.success("Student Deleted")
    

        
