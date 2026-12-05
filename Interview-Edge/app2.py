import streamlit as st
from streamlit_option_menu import option_menu


from MyPages.home import show_home
from MyPages.AboutUs import show_about
from MyPages.admin import show_admin
from db import create_db

create_db()

st.set_page_config(page_title="Interview Edge", page_icon="📄", layout="centered")


def show_admin_app():

    
    with st.sidebar:
        selected = option_menu(
            menu_title="Admin Menu:",
            options=("Home", "Admin Panel", "AboutUs", "Log Out"),
            icons=("house", "person-circle", "info-circle", "box-arrow-right"),
            menu_icon="menu-button-wide",
            default_index=0,
        )

        
        if selected == "Log Out":
            st.session_state.page = "login"
            st.session_state.role = None
            st.rerun()

    
    if selected == "Home":
        show_home()

    elif selected == "Admin Panel":
        show_admin()

    elif selected == "AboutUs":
        show_about()