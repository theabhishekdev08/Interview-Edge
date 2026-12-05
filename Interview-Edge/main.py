import streamlit as st

st.set_page_config(page_title="Interview Edge", layout="wide",page_icon="📃")


if "page" not in st.session_state:
    st.session_state.page = "login"

if "role" not in st.session_state:
    st.session_state.role = None



def login_page():

    st.title("🔐 Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    st.markdown("---")

    
    outer_col1, outer_col2, outer_col3 = st.columns([1, 2, 1])

    with outer_col2:
        inner_col1, inner_col2 = st.columns(2)

        
        with inner_col1:
            if st.button("🚀 Login", use_container_width=True):

                if username == "Abhishek08" and password == "3008":
                    st.session_state.role = "admin"
                    st.session_state.page = "admin"
                    st.rerun()

                elif username and password:
                    st.session_state.role = "user"
                    st.session_state.page = "user"
                    st.rerun()

                else:
                    st.error("Enter credentials")

        
        with inner_col2:
            if st.button("🆕 Sign Up", use_container_width=True):
                st.session_state.page = "signup"
                st.rerun()



def signup_page():

    st.title("🆕 Create New Account")

    new_user = st.text_input("Create Username")
    new_pass = st.text_input("Create Password", type="password")

    if st.button("Create Account"):
        st.success("Account Created Successfully!")
        st.session_state.page = "login"
        st.rerun()

    st.markdown("---")

    if st.button("⬅️ Back to Login"):
        st.session_state.page = "login"
        st.rerun()



if st.session_state.page == "login":
    login_page()

elif st.session_state.page == "signup":
    signup_page()

elif st.session_state.page == "user":
    import app
    app.show_user_app()

elif st.session_state.page == "admin":
    import app2
    app2.show_admin_app()