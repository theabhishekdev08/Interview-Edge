import streamlit as st
import sqlite3
import pandas as pd

def show_admin():


   
    st.title("📊 Admin Panel")

    conn = sqlite3.connect("interview_edge.db")
    df = pd.read_sql_query("SELECT * FROM results", conn)
    conn.close()

    if df.empty:
        st.warning("No records found")
        return

    cols_order = ["id", "name", "email", "phone", "date", "time", "score"]
    df = df[cols_order]

    
    st.markdown("""
    <style>
    .header-box {
        font-weight: bold;
        color: #00ADB5;
        border-bottom: 2px solid #2d3748;
        padding-bottom: 8px;
        margin-bottom: 12px;
        text-align: center;
        font-size: 16px;
    }

    .cell {
        text-align: center;
        font-size: 14px;
        color: #e2e8f0;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .score-pill {
        background-color: #022c22;
        padding: 4px 10px;
        border-radius: 6px;
        color: #00ffcc;
        font-weight: bold;
    }

    .stButton > button {
        height: 38px !important;
        width: 38px !important;
        border-radius: 8px !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 📋 Candidate Records")

    
    grid = [0.5, 2, 3, 2, 1.5, 1.5, 1, 1.5]
    labels = ["ID", "Name", "Email", "Phone", "Date", "Time", "Score", "Action"]

    cols = st.columns(grid)
    for col, label in zip(cols, labels):
        col.markdown(f"<div class='header-box'>{label}</div>", unsafe_allow_html=True)

    for _, row in df.iterrows():
        c1, c2, c3, c4, c5, c6, c7, c8 = st.columns(grid)

        c1.markdown(f"<div class='cell'>{row['id']}</div>", unsafe_allow_html=True)
        c2.markdown(f"<div class='cell'>{row['name']}</div>", unsafe_allow_html=True)
        c3.markdown(f"<div class='cell'>{row['email']}</div>", unsafe_allow_html=True)
        c4.markdown(f"<div class='cell'>{row['phone']}</div>", unsafe_allow_html=True)
        c5.markdown(f"<div class='cell'>{row['date']}</div>", unsafe_allow_html=True)
        c6.markdown(f"<div class='cell'>{row['time']}</div>", unsafe_allow_html=True)

        c7.markdown(
            f"<div class='cell'><span class='score-pill'>{row['score']}</span></div>",
            unsafe_allow_html=True
        )

        with c8:
            col1, col2 = st.columns(2)

            with col1:
                if st.button("🗑️", key=f"del_{row['id']}"):
                    conn = sqlite3.connect("interview_edge.db")
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM results WHERE id=?", (row["id"],))
                    conn.commit()
                    conn.close()
                    st.rerun()

            with col2:
                if st.button("✏️", key=f"edit_{row['id']}"):
                    st.session_state.edit_id = row["id"]
                    st.rerun()

        st.markdown("<hr style='margin:4px 0px; border:0.1px solid #2d3748'>", unsafe_allow_html=True)

    
    if "edit_id" in st.session_state:
        st.markdown("---")
        st.subheader(f"✏️ Edit Candidate (ID: {st.session_state.edit_id})")

        conn = sqlite3.connect("interview_edge.db")
        cursor = conn.cursor()
        cursor.execute("SELECT name, email, phone, score FROM results WHERE id=?",
                       (st.session_state.edit_id,))
        data = cursor.fetchone()
        conn.close()

        if data:
            with st.form("edit_form"):
                c1, c2 = st.columns(2)

                name = c1.text_input("Name", value=data[0])
                email = c2.text_input("Email", value=data[1])
                phone = c1.text_input("Phone", value=data[2])
                score = c2.number_input("Score", min_value=0, value=int(data[3]))

                b1, b2 = st.columns(2)

                if b1.form_submit_button("💾 Save"):
                    conn = sqlite3.connect("interview_edge.db")
                    cursor = conn.cursor()
                    cursor.execute("""
                        UPDATE results SET name=?, email=?, phone=?, score=? WHERE id=?
                    """, (name, email, phone, score, st.session_state.edit_id))
                    conn.commit()
                    conn.close()

                    del st.session_state.edit_id
                    st.success("Updated!")
                    st.rerun()

                if b2.form_submit_button("❌ Cancel"):
                    del st.session_state.edit_id
                    st.rerun()