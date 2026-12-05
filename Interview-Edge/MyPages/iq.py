import streamlit as st
import ollama
import re
import time


try:
    from streamlit_autorefresh import st_autorefresh
except:
    st_autorefresh = None



def parse_time(time_str):
    try:
        parts = list(map(int, time_str.split(":")))
        if len(parts) == 2:
            return parts[0]*60 + parts[1]
        elif len(parts) == 3:
            return parts[0]*3600 + parts[1]*60 + parts[2]
    except:
        return 0
    return 0



def generate_gk_questions(level):
    prompt = f"""
Generate EXACTLY 20 General Knowledge MCQs.

STRICT FORMAT (DO NOT BREAK):

Q1:
Question text
A. option
B. option
C. option
D. option
Answer: A

RULES:
- MUST generate Q1 to Q20
- Questions should be GENERAL KNOWLEDGE (history, science, geography, current affairs)
- DO NOT include skills
- ONLY 4 options (A,B,C,D)
- Answer must be like: Answer: A
- No explanation

Difficulty: {level}
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']



def parse_mcqs(mcq_text):
    questions = []
    blocks = re.split(r"Q\d+[:.]", mcq_text)

    for block in blocks:
        if not block.strip():
            continue

        lines = [l.strip() for l in block.strip().split("\n") if l.strip()]

        if len(lines) < 5:
            continue

        question = lines[0]
        option_lines = lines[1:]

        options = []
        answer = ""

        for line in option_lines:
            if line.startswith(("A.", "B.", "C.", "D.")):
                options.append(line)
            elif "Answer:" in line:
                answer = line.split("Answer:")[-1].strip()

        if len(options) == 4:
            questions.append({
                "question": question,
                "options": options,
                "answer": answer
            })

    return questions



def show_gk_test():

    
    st.markdown("""
    <style>
    .timer-box {
        background-color: #111827;
        padding: 12px 16px;
        border-radius: 10px;
        text-align: center;
        position: fixed;
        top: 60px;
        right: 20px;
        width: 150px;
        z-index: 9999;
    }
    .timer-text {
        font-size: 24px;
        color: #00FFCC;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

    
    col1, col2 = st.columns([6, 4])

    with col1:
        st.markdown("### 🌍 General Knowledge Test")

    if "gk_level" not in st.session_state:
        st.session_state.gk_level = "Easy"

    with col2:
        b1, b2, b3 = st.columns(3)
        if b1.button("👌 Easy"):
            st.session_state.gk_level = "Easy"
        if b2.button("👍 Medium"):
            st.session_state.gk_level = "Medium"
        if b3.button("👎 Hard"):
            st.session_state.gk_level = "Hard"

    st.info(f"Selected Level: {st.session_state.gk_level}")

    st.markdown("---")

    time_input = st.text_input("⏳ Set Timer", "05:00")

    
    if st.button("🚀 Generate GK Test"):

        st.session_state.gk_questions = []
        st.session_state.gk_answers = {}

        with st.spinner("Generating Questions..."):
            raw = generate_gk_questions(st.session_state.gk_level)
            questions = parse_mcqs(raw)

            if not questions:
                st.error("❌ Failed to generate questions")
                return

            st.session_state.gk_questions = questions
            st.session_state.gk_timer_running = True

            # TIMER
            st.session_state.gk_start = time.time()
            st.session_state.gk_total = parse_time(time_input)
            st.session_state.gk_auto = False

            st.success("✅ Test Ready!")

    
    if "gk_questions" in st.session_state and st.session_state.gk_questions:

        
        if "gk_start" in st.session_state and st.session_state.get("gk_timer_running", False):

            if st_autorefresh:
                st_autorefresh(interval=1000, key="gk_timer")

            elapsed = int(time.time() - st.session_state.gk_start)
            remaining = max(0, st.session_state.gk_total - elapsed)

            mins, secs = divmod(remaining, 60)
            t = f"{mins:02d}:{secs:02d}"

            st.markdown(f"""
            <div class="timer-box">
                <div class="timer-text">⏱ {t}</div>
            </div>
            """, unsafe_allow_html=True)

            if remaining <= 0:
                st.session_state.gk_auto = True
                st.warning("⏰ Time's up!")

        st.markdown("## 📋 Answer the Questions")

        for i, q in enumerate(st.session_state.gk_questions):
            st.markdown(f"**Q{i+1}. {q['question']}**")

            selected = st.radio(
                f"Select answer for Q{i+1}",
                q["options"],
                key=f"gk_{i}"
            )

            st.session_state.gk_answers[i] = selected

    
        submit = st.button("📊 Submit GK Test")


        if submit:
         st.session_state.gk_timer_running = False
         st.session_state.gk_auto = True
         st.session_state.show_result = True

        if st.session_state.get("gk_auto", False):

         score = 0
         total = len(st.session_state.gk_questions)

         for i, q in enumerate(st.session_state.gk_questions):
          user_ans = st.session_state.gk_answers.get(i, "")
          if user_ans.startswith(q["answer"]):
             score += 1

         st.success(f"🎯 Score: {score} / {total}")

    
         with st.expander("📖 Show Answers"):
                for i, q in enumerate(st.session_state.gk_questions):
                    st.write(f"Q{i+1} → {q['answer']}")