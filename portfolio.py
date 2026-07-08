import streamlit as st

st.set_page_config(
    page_title="Data Analytics Portfolio",
    page_icon="📊",
    layout="wide"
)

# Header
st.title("📊 Data Analytics")
st.subheader("RACHAGORLA SRINIVASULU")

st.markdown("""
### Professional Portfolio

**GitHub:** https://github.com/Srinivas230358

**LinkedIn:** Srinivasulu R
""")

st.divider()

# About
st.header("👨‍💻 About Me")

st.write("""
Aspiring Data Analyst with hands-on experience in Data Cleaning,
Exploratory Data Analysis (EDA), Business Intelligence, Dashboard Development,
Data Storytelling, and Statistical Validation.

Throughout this internship, I completed end-to-end analytics projects using
Python, Pandas, NumPy, Matplotlib, Plotly, Streamlit, SQL, and GitHub.
""")

st.divider()

# Skills
st.header("🛠 Technical Skills")

skills = [
    "Data Analytics",
    "Python",
    "Business Intelligence",
    "Dashboard Development"
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Plotly",
    "Streamlit",
    "SQL",
    "Git & GitHub",
    "VS Code",
]

st.write(skills)

st.divider()

# Projects
st.header("📂 Internship Projects")

# Task 1
st.subheader("Task 1 - Data Immersion & Wrangling")

st.markdown("""
**GitHub Repository:**  
https://github.com/Srinivas230358/ApexPlanet-Task1-Data-Wrangling

**LinkedIn Video:**  
https://www.linkedin.com/posts/srinivasulu-r-6809582b8_dataanalytics-python-pandas-ugcPost-7461772115843817472-ipb_?utm_source=share&utm_medium=member_android&rcm=ACoAAExQusABWyDomLxhhaqeJJhiZONh-LREpJ0
""")

# Task 2
st.subheader("Task 2 - Exploratory Data Analysis (EDA) & Business Intelligence")

st.markdown("""
**GitHub Repository:**  
https://github.com/Srinivas230358/ApexPlanet-Task2-DataAnalytics-Dashboard.git

**LinkedIn Video:**  
https://www.linkedin.com/posts/srinivasulu-r-6809582b8_apexplanet-dataanalytics-dataanalysis-activity-7466682637932204032-qHhr?utm_source=share&utm_medium=member_android&rcm=ACoAAExQusABWyDomLxhhaqeJJhiZONh-LREpJ0
""")

# Task 3
st.subheader("Task 3 - Deep-Dive Analysis & Interactive Dashboarding")

st.markdown("""
**GitHub Repository:**  
https://github.com/Srinivas230358/ApexPlanet-Task3-Business-Insights-Dashboard.git

**LinkedIn Video:**  
https://www.linkedin.com/posts/srinivasulu-r-6809582b8_dataanalytics-powerbi-businessintelligence-activity-7471107174157529088-bSU7?utm_source=share&utm_medium=member_android&rcm=ACoAAExQusABWyDomLxhhaqeJJhiZONh-LREpJ0
""")

# Task 4
st.subheader("Task 4 - Data Storytelling & Statistical Validation")

st.markdown("""
**GitHub Repository:**  
https://github.com/Srinivas230358/ApexPlanet-Task4-Data-Storytelling-Statistical-Validation

**LinkedIn Video:**  
https://www.linkedin.com/posts/srinivasulu-r-6809582b8_dataanalytics-datastorytelling-hypothesistesting-activity-7473570133849079808-I_my?utm_source=share&utm_medium=member_android&rcm=ACoAAExQusABWyDomLxhhaqeJJhiZONh-LREpJ0
""")

st.divider()

# Internship Summary
st.header("📈 Internship Summary")

st.write("""
✅ Data Cleaning & Preprocessing

✅ Exploratory Data Analysis (EDA)

✅ Business Intelligence

✅ Interactive Dashboard Development

✅ Data Storytelling

✅ Statistical Validation & Hypothesis Testing

✅ GitHub Project Management

✅ Professional Documentation & Presentation
""")

st.divider()

# Contact
st.header("📞 Contact")

st.markdown("""
**Name:** RACHAGORLA SRINIVASULU

**GitHub:** https://github.com/Srinivas230358

**LinkedIn:** Srinivasulu R
""")

st.success("Data Analytics Internship Portfolio Successfully Created 🚀")