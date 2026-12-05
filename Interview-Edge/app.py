import streamlit as st
from streamlit_option_menu import option_menu


from MyPages.home import show_home
from MyPages.upload import show_upload
from MyPages.test import show_test
from MyPages.Visualization import show_visualization
from MyPages.helpbot import show_helpbot
from MyPages.AboutUs import show_about
from MyPages.iq import show_gk_test



st.set_page_config(page_title="Interview Edge", page_icon="📄", layout="centered")


def show_user_app():


    with st.sidebar:
        selected = option_menu(
            menu_title="Interview Edge Menu:",
            options=("Home","Upload Resume","Test","Visualization","IQ Test","HelpBot","AboutUs","Log Out"),
            icons=("house","file-earmark-arrow-up","clipboard-check","bar-chart","cpu","robot","info-circle","box-arrow-right"),
            menu_icon="menu-button-wide",
            default_index=0,
        )


        if selected == "Log Out":
            
            for key in list(st.session_state.keys()):
                del st.session_state[key]

            st.session_state.page = "login"
            st.rerun()


    if selected == "Home":
        show_home()

    elif selected == "Upload Resume":
        show_upload()

    elif selected == "Test":
        show_test()

    elif selected == "IQ Test":
        show_gk_test()

    elif selected == "Visualization":
        show_visualization()

    elif selected == "AboutUs":
        show_about()

    elif selected == "HelpBot":
        show_helpbot()