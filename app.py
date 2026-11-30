import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image

# ---------------- LOGIN ----------------

if "login" not in st.session_state:
    st.session_state.login = False

if "profiles" not in st.session_state:
    st.session_state.profiles = []

if "feedback" not in st.session_state:
    st.session_state.feedback = []

st.title("College Management & Analytics Dashboard")

if st.session_state.login == False:

    st.header("Login Dashboard")

    username = st.text_input("Enter Username")
    password = st.text_input("Enter Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.login = True
            st.success("Login Successful!")
            st.rerun()
        else:
            st.error("Invalid Username or Password")

# ---------------- AFTER LOGIN ----------------

else:

    st.sidebar.title("Dashboard Menu")

    menu = st.sidebar.radio(
        "Select Module",
        ["Sales Analysis", "Student Profile",
         "Student Feedback", "Image Upload"]
    )

    if st.sidebar.button("Logout"):
        st.session_state.login = False
        st.rerun()

    # ---------------- SALES ANALYSIS ----------------

    if menu == "Sales Analysis":

        st.header("Sales Analysis Dashboard")

        uploaded_file = st.file_uploader(
            "Upload Sales CSV",
            type=["csv"]
        )

        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)

        else:
            df = pd.DataFrame({
                "Product": ["Laptop", "Phone", "Laptop", "Tablet", "Phone"],
                "Category": ["Electronics", "Electronics", "Electronics",
                             "Accessories", "Electronics"],
                "Region": ["South", "North", "East", "West", "South"],
                "Units": [10, 20, 15, 12, 25],
                "Revenue": [500000, 300000, 750000, 120000, 375000]
            })

        st.subheader("Filter Sales Data")

        products = st.multiselect(
            "Select Product",
            df["Product"].unique(),
            default=list(df["Product"].unique())
        )

        categories = st.multiselect(
            "Select Category",
            df["Category"].unique(),
            default=list(df["Category"].unique())
        )

        regions = st.multiselect(
            "Select Region",
            df["Region"].unique(),
            default=list(df["Region"].unique())
        )

        filtered_df = df[
            (df["Product"].isin(products)) &
            (df["Category"].isin(categories)) &
            (df["Region"].isin(regions))
        ]

        st.subheader("Sales Metrics")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Revenue", filtered_df["Revenue"].sum())

        col2.metric("Total Units", filtered_df["Units"].sum())

        if len(filtered_df) > 0:
            average = filtered_df["Revenue"].mean()
        else:
            average = 0

        col3.metric("Average Revenue", round(average, 2))

        st.subheader("Sales Records")
        st.dataframe(filtered_df)

        st.subheader("Product-wise Sales")

        if len(filtered_df) > 0:
            product_sales = filtered_df.groupby("Product")["Revenue"].sum()
            st.bar_chart(product_sales)

        st.subheader("Category-wise Sales")

        if len(filtered_df) > 0:
            category_sales = filtered_df.groupby("Category")["Revenue"].sum()

            fig, ax = plt.subplots()
            ax.pie(
                category_sales,
                labels=category_sales.index,
                autopct="%1.1f%%"
            )
            st.pyplot(fig)

    # ---------------- STUDENT PROFILE ----------------

    elif menu == "Student Profile":

        st.header("Student Profile Dashboard")

        name = st.text_input("Student Name")
        email = st.text_input("Email")
        mobile = st.text_input("Mobile Number")

        from datetime import date

        dob = st.date_input(
            "Date of Birth",
            value=date(2005, 1, 1),
            min_value=date(1990, 1, 1),
            max_value=date.today(),
            format="DD/MM/YYYY"
)
        department = st.selectbox(
            "Department",
            ["CSE", "ISE", "ECE", "ME", "Civil"]
        )

        semester = st.selectbox(
            "Semester",
            ["1st", "2nd", "3rd", "4th",
             "5th", "6th", "7th", "8th"]
        )

        gender = st.radio(
            "Gender",
            ["Male", "Female", "Other"]
        )

        skills = st.multiselect(
            "Technical Skills",
            ["C", "Python", "Java", "HTML", "CSS", "SQL"]
        )

        description = st.text_area("Description")

        if st.button("Submit Profile"):

            if name == "" or email == "" or mobile == "":
                st.warning("Please fill all required fields")

            else:
                profile = {
                    "Name": name,
                    "Email": email,
                    "Mobile": mobile,
                    "DOB": str(dob),
                    "Department": department,
                    "Semester": semester,
                    "Gender": gender,
                    "Skills": skills,
                    "Description": description
                }

                st.session_state.profiles.append(profile)

                st.success("Profile Submitted Successfully!")

        st.subheader("Submitted Student Profiles")

        for profile in st.session_state.profiles:
            st.write(profile)

    # ---------------- STUDENT FEEDBACK ----------------

    elif menu == "Student Feedback":

        st.header("Student Feedback Dashboard")

        student_name = st.text_input("Student Name")

        department = st.selectbox(
            "Select Department",
            ["CSE", "ISE", "ECE", "ME", "Civil"]
        )

        subject = st.selectbox(
            "Select Subject",
            ["Python", "Java", "Data Structures", "DBMS"]
        )

        teaching = st.slider("Teaching Rating", 1, 10, 5)

        content = st.slider("Content Rating", 1, 10, 5)

        laboratory = st.slider("Laboratory Rating", 1, 10, 5)

        suggestions = st.text_area("Suggestions")

        if st.button("Submit Feedback"):

            if student_name == "":
                st.warning("Please enter student name")

            else:
                average = (teaching + content + laboratory) / 3

                record = {
                    "Name": student_name,
                    "Department": department,
                    "Subject": subject,
                    "Teaching": teaching,
                    "Content": content,
                    "Laboratory": laboratory,
                    "Average": average,
                    "Suggestions": suggestions
                }

                st.session_state.feedback.append(record)

                st.success("Feedback Submitted Successfully!")

        st.subheader("Feedback Records")

        if len(st.session_state.feedback) > 0:

            feedback_df = pd.DataFrame(st.session_state.feedback)

            st.dataframe(feedback_df)

            overall_average = feedback_df["Average"].mean()

            st.metric(
                "Overall Average Rating",
                round(overall_average, 2)
            )

            st.subheader("Feedback Rating Chart")

            st.line_chart(feedback_df["Average"])

        else:
            st.write("No feedback submitted yet.")

    # ---------------- IMAGE UPLOAD ----------------

    elif menu == "Image Upload":

        st.header("Image Upload Dashboard")

        uploaded_images = st.file_uploader(
            "Upload Images",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=True
        )

        if uploaded_images:

            st.subheader("Image Gallery")

            for i in range(0, len(uploaded_images), 2):

                cols = st.columns(2)

                for j in range(2):

                    if i + j < len(uploaded_images):

                        file = uploaded_images[i + j]

                        image = Image.open(file)

                        with cols[j]:

                            st.image(image, caption=file.name)

                            st.write("Width:", image.width)
                            st.write("Height:", image.height)

                            st.write(
                                "File Size:",
                                round(file.size / 1024, 2),
                                "KB"
                            )