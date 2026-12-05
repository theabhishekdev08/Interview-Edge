import streamlit as st

def show_about():

    
    st.title("🚀 Interview Edge")

    st.subheader("AI-Based Intelligent Candidate Screening & Hiring Prediction System")

    st.markdown("---")

    
    st.write("""
    Interview Edge is a smart AI-powered platform designed to simplify and automate the recruitment process.
    
    It helps companies evaluate candidates faster, more accurately, and without bias using Machine Learning.
    """)

    
    st.markdown("## 💡 What It Does")
    st.write("""
    - Analyzes resumes automatically  
    - Extracts skills, education, and experience  
    - Generates personalized interview questions  
    - Conducts MCQ-based skill tests  
    - Evaluates candidate performance  
    """)

    
    st.markdown("## ⚙️ Key Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📄 Resume Parsing\n\nExtracts candidate data automatically")
        st.info("🧠 AI Question Generation\n\nCreates smart interview questions")

    with col2:
        st.info("📝 MCQ Test\n\nSkill-based test with timer")
        st.info("📊 Performance Analysis\n\nShows strengths & weaknesses")

    
    st.markdown("## 💻 Technologies Used")

    st.write("""
    - **Frontend:** Streamlit  
    - **Backend:** Python  
    - **AI/ML:** Ollama (LLaMA 3.2), NLP  
    - **Libraries:** SpaCy, Pandas, Regex  
    """)

    
    st.markdown("## 🚀 Why It’s Important")

    st.write("""
    In modern hiring, recruiters receive thousands of applications.  
    Interview Edge reduces manual work, speeds up screening, and ensures fair evaluation using AI.
    
    It helps organizations make faster and smarter hiring decisions.
    """)

    st.markdown("---")

    
    st.caption("Developed by Abhishek 💻")