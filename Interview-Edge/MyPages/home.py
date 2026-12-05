import streamlit as st
import base64

def show_home():

    
    st.set_page_config(page_title="Interview Edge", layout="wide")

    st.markdown("""
    <style>
    body {
        background-color: #0f172a;
    }

    div.stButton > button {
        background-color: #00ADB5;
        color: white;
        border-radius: 25px;
        padding: 10px 25px;
        font-size: 16px;
        border: none;
        width: 100%;
    }

    div.stButton > button:hover {
        background-color: #028a91;
        color: white;
    }

    /* Feature Cards */
    .feature-card {
        background-color: #111827;
        padding: 20px;
        border-radius: 15px;
        height: 140px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 4px 10px rgba(0,0,0,0.3);
    }

    .feature-title {
        font-size: 18px;
        font-weight: bold;
        color: white;
    }

    .feature-text {
        font-size: 14px;
        color: #d1d5db;
    }

    /* Tech Cards */
    .tech-card {
        background-color: #111827;
        padding: 15px;
        border-radius: 12px;
        text-align: center;
        height: 80px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

    
    col1, col2 = st.columns([8, 2])

    with col1:
        st.markdown("## 📄 Interview Edge")
        st.write("Interview Edge is an AI-based system that automates resume analysis and candidate evaluation.")

    # with col2:
        # if st.button("🔐 Login", use_container_width=True):
        #     st.info("Login clicked!")
  
    # st.markdown("<hr style='border:1px solid #1f2937;'>", unsafe_allow_html=True)

    try:
        with open("video.mp4", "rb") as f:
            video_bytes = f.read()
            video_base64 = base64.b64encode(video_bytes).decode()

        st.markdown(f"""
        <video width="100%" autoplay muted loop playsinline style="border-radius:15px;">
            <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
        </video>
        """, unsafe_allow_html=True)

    except:
        st.warning("⚠️ video.mp4 not found")

    
    st.markdown("<br><br>", unsafe_allow_html=True)


    st.markdown("## 🚀 Features")

    f1, f2, f3 = st.columns(3)

    with f1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">📄 Resume Analysis</div>
            <div class="feature-text">
            Automatically extracts skills and information from resumes using NLP.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with f2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">🧠 AI MCQ Test</div>
            <div class="feature-text">
            Generates intelligent skill-based questions using LLM (Ollama).
            </div>
        </div>
        """, unsafe_allow_html=True)

    with f3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">⏱ Timed Assessment</div>
            <div class="feature-text">
            Real-time countdown timer with auto-submit and scoring system.
            </div>
        </div>
        """, unsafe_allow_html=True)

    
    st.markdown("<br>", unsafe_allow_html=True)

    
    st.markdown("## 🛠️ Technologies Used")

    t1, t2, t3, t4 = st.columns(4)

    with t1:
        st.markdown('<div class="tech-card">🐍 Python</div>', unsafe_allow_html=True)

    with t2:
        st.markdown('<div class="tech-card">⚡ Streamlit</div>', unsafe_allow_html=True)

    with t3:
        st.markdown('<div class="tech-card">🤖 Ollama LLM</div>', unsafe_allow_html=True)

    with t4:
        st.markdown('<div class="tech-card">📊 Plotly</div>', unsafe_allow_html=True)


    st.markdown("<br>", unsafe_allow_html=True)

    
    st.markdown("## 🎯 Why This Project Matters")

    st.markdown("""
    - ✔ Automates hiring process  
    - ✔ Reduces manual screening effort  
    - ✔ Provides objective candidate evaluation  
    - ✔ Helps companies find the best talent faster  
    - ✔ Gives candidates real interview experience  
    """)

    
    st.markdown("<br>", unsafe_allow_html=True)


# Run function
# show_home()