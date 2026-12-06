import streamlit as st
import PyPDF2
import plotly.graph_objects as go

# Page Config
st.set_page_config(page_title="AI Resume Screening System")

# Custom CSS
st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #1a1a2e,
        #16213e,
        #0f3460,
        #533483
    );
}

h1 {
    color: #00ffd5 !important;
    text-align: center;
}

h3 {
    color: #ffcc00 !important;
}

[data-testid="stFileUploader"] {
    background-color: rgba(255,255,255,0.08);
    padding: 15px;
    border-radius: 15px;
}

[data-testid="stTextArea"] textarea {
    background-color: #222;
    color: white;
    border-radius: 10px;
}

.stButton > button {
    background: linear-gradient(90deg,#00ffd5,#00aaff);
    color: black;
    border-radius: 12px;
    font-weight: bold;
    height: 50px;
    width: 200px;
}

.stButton > button:hover {
    background: linear-gradient(90deg,#ff00ff,#00ffd5);
    color: white;
}

</style>
""", unsafe_allow_html=True)

# Title
st.title("📄 AI-Powered Resume Screening & Skill Gap Analysis System Using NLP")

st.markdown("""
### Smart Recruitment Assistant

This system analyzes resumes and compares them with job descriptions using NLP-inspired skill matching techniques.
""")

# PDF Text Extract Function
def extract_text_from_pdf(pdf_file):
    text = ""

    pdf_reader = PyPDF2.PdfReader(pdf_file)

    for page in pdf_reader.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text


# Skills Database
skills = [
    "python",
    "machine learning",
    "sql",
    "power bi",
    "excel",
    "java",
    "deep learning",
    "data analysis",
    "html",
    "css",
    "javascript",
    "streamlit",
    "pandas",
    "numpy",
    "git",
    "github"
]

# Inputs
uploaded_resume = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

job_desc = st.text_area(
    "Paste Job Description"
)

# Analyze Button
if st.button("Analyze Resume"):

    if uploaded_resume and job_desc:

        resume = extract_text_from_pdf(uploaded_resume)

        required_skills = []

        for skill in skills:
            if skill in job_desc.lower():
                required_skills.append(skill)

        matched_skills = []

        for skill in required_skills:
            if skill in resume.lower():
                matched_skills.append(skill)

        if len(required_skills) > 0:
            score = round(
                (len(matched_skills) / len(required_skills)) * 100,
                2
            )
        else:
            score = 0

        # Gauge Chart
        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=score,
                title={'text': "Resume Match Score"},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "green"},
                    'steps': [
                        {'range': [0, 40], 'color': "red"},
                        {'range': [40, 70], 'color': "orange"},
                        {'range': [70, 100], 'color': "lightgreen"}
                    ]
                }
            )
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown(f"### Match Percentage: {score}%")

        # Missing Skills
        st.subheader("❌ Missing Skills")

        missing_skills = []

        for skill in required_skills:
            if skill not in resume.lower():
                missing_skills.append(skill)

        if missing_skills:
            for skill in missing_skills:
                st.write("❌", skill)
        else:
            st.write("✅ No Missing Skills Found")

        # Detected Skills
        st.subheader("✅ Detected Skills")

        found_skills = []

        for skill in skills:
            if skill in resume.lower():
                found_skills.append(skill)

        for skill in found_skills:
            st.write("✅", skill)

        # Recommendation
        st.subheader("📊 Recommendation")

        if score >= 80:
            st.success("Excellent Match ✅")

        elif score >= 60:
            st.warning("Good Match ⚠️")

        elif score >= 40:
            st.info("Average Match 📄")

        else:
            st.error("Low Match - Improve Skills ❌")

    else:
        st.warning("Please upload a resume and enter a job description.")
        