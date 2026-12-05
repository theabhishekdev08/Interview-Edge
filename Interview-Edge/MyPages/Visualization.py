import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


def show_visualization():

    st.title("📊 Test Performance Analytics")

    if "results" not in st.session_state:
        st.warning("⚠️ No test data available. Please complete test first.")
        return

    df = pd.DataFrame(st.session_state.results)

    total_questions = len(df)
    correct = df["is_correct"].sum()
    wrong = total_questions - correct
    accuracy = (correct / total_questions) * 100 if total_questions > 0 else 0

    
    if "skill" not in df.columns:
        df["skill"] = "Unknown"

    
    total_time = st.session_state.get("total_time", 0)
    start_time = st.session_state.get("start_time", None)
    end_time = st.session_state.get("end_time", None)

    time_taken = 0
    if start_time and end_time:
        time_taken = int(end_time - start_time)

    
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📌 Overview",
        "📊 Accuracy",
        "🧠 Skill Analysis",
        "❌ Weak Skills",
        "⏱ Time Analysis"
    ])

    
    with tab1:
       st.subheader("Overall Performance")

       col1, col2, col3 = st.columns(3)

       with col1:
         st.metric("Total Questions", total_questions)

       with col2:
        st.metric("Correct Answers", correct)

       with col3:
        st.metric("Wrong Answers", wrong)
       fig1, ax1 = plt.subplots(figsize=(4,4))
       ax1.pie([correct, wrong], labels=["Correct", "Wrong"], autopct='%1.1f%%',radius=0.7 )
       ax1.set_title("Correct vs Wrong")
       st.pyplot(fig1)
       plt.close(fig1)
       # Chatbot Section Title
       st.markdown("""
        <style>
        .chatbot-container {
            text-align: center;
            padding: 25px;
            margin-top: 20px;
            margin-bottom: 30px;
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            border-radius: 18px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.25);
        }

        .chatbot-title {
            font-size: 42px;
            font-weight: 800;
            color: white;
            margin-bottom: 10px;
            letter-spacing: 1px;
        }

        .chatbot-subtitle {
            font-size: 18px;
            color: #dcdcdc;
            font-style: italic;
            margin-top: 0;
        }
        </style>

        <div class="chatbot-container">
            <div class="chatbot-subtitle">🔵 Color is Show Total Correct Answers </div>
            <div class="chatbot-subtitle">
                🟠 Color is Show Total Wrong Answers.
            </div>
        </div>
        """, unsafe_allow_html=True)

    
    with tab2:
     st.subheader("Accuracy")

     fig2, ax = plt.subplots(figsize=(6,4))

     x = [1, 2, 3, 4, 5]   
     y = [40, 55, 60, 70, 85]  


     fig2.patch.set_facecolor('#f5f0ff')     
     ax.set_facecolor('#f5f0ff')

     ax.plot(x, y, marker='o', linewidth=2)


     ax.grid(True, which='both', linestyle='-', linewidth=0.5)


     ax.set_xlabel("Test Attempt")
     ax.set_ylabel("Accuracy (%)")
     ax.set_title("Accuracy Progress")

     st.pyplot(fig2)
     plt.close(fig2)

    
    with tab3:
      st.subheader("Skill-wise Correct Answers")

    
      correct_df = df[df["is_correct"] == True]
      skill_correct = correct_df["skill"].value_counts()

      fig3, ax3 = plt.subplots(figsize=(6,4))

      skill_correct.plot(kind="bar", ax=ax3)

      ax3.set_ylabel("Correct Answers")
      ax3.set_xlabel("Skill")
      ax3.set_title("Correct Answers by Skill")
      ax3.set_yticks(range(0, int(skill_correct.max()) + 2))
      st.pyplot(fig3)
      plt.close(fig3)
      st.markdown("""
        <style>
        .chatbot-container {
            text-align: center;
            padding: 25px;
            margin-top: 20px;
            margin-bottom: 30px;
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            border-radius: 18px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.25);
        }

        .chatbot-title {
            font-size: 42px;
            font-weight: 800;
            color: white;
            margin-bottom: 10px;
            letter-spacing: 1px;
        }

        .chatbot-subtitle {
            font-size: 18px;
            color: #dcdcdc;
            font-style: italic;
            margin-top: 0;
        }
        </style>

        <div class="chatbot-container">
            <div class="chatbot-subtitle">Y-axis Show Correct Answers </div>
            <div class="chatbot-subtitle">
                X-axis Show Skills.
            </div>
        </div>
        """, unsafe_allow_html=True)

    
    with tab4:
        st.subheader("Weak Skills")

        wrong_df = df[df["is_correct"] == False]

        if not wrong_df.empty:
            weak_skills = wrong_df["skill"].value_counts()

            fig4, ax4 = plt.subplots()
            weak_skills.plot(kind="bar", ax=ax4)
            ax4.set_ylabel("Wrong Answers")
            ax4.set_xlabel("Skill")
            ax4.set_yticks(range(0, int(weak_skills.max()) + 2))
            st.pyplot(fig4)
            st.markdown("""
        <style>
        .chatbot-container {
            text-align: center;
            padding: 25px;
            margin-top: 20px;
            margin-bottom: 30px;
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            border-radius: 18px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.25);
        }

        .chatbot-title {
            font-size: 42px;
            font-weight: 800;
            color: white;
            margin-bottom: 10px;
            letter-spacing: 1px;
        }

        .chatbot-subtitle {
            font-size: 18px;
            color: #dcdcdc;
            font-style: italic;
            margin-top: 0;
        }
        </style>

        <div class="chatbot-container">
            <div class="chatbot-subtitle">Y-axis Show Wrong Answers </div>
            <div class="chatbot-subtitle">
                X-axis Show Skills.
            </div>
        </div>
        """, unsafe_allow_html=True)
        else:
            st.success("🎉 No weak areas! Excellent performance.")
            

    
    with tab5:
     st.subheader("Time Analysis")

     mins_taken, secs_taken = divmod(time_taken, 60)
     mins_total, secs_total = divmod(total_time, 60)
     col1,col2 = st.columns(2)
     with col1:
      st.metric("Time Taken by User", f"{mins_taken}m {secs_taken}s")
     with col2:
      st.metric("Time Limit Selected by User", f"{mins_total}m {secs_total}s")
      st.markdown("""
      <style>
       div.stProgress > div > div > div {
       height: 25px;   /* 🔥 increase this value */
       }
       </style>
       """, unsafe_allow_html=True)
     usage = (time_taken / total_time) * 100

     st.subheader("⏱ Time Usage")

     st.progress(min(100, max(0, int(usage))))
     st.write(f"{usage:.1f}% of time used")