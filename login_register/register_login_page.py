# import streamlit as st
# import pybase64
# # from streamlit_lottie import st_lottie
# # import requests
# from streamlit_option_menu import option_menu
# import login_register


# def reg_log():

#     with st.sidebar:

#         #Regester Login
#         opt_men = option_menu("Account",["Login","Register","Raw Data"],icons=["box-arrow-in-right","person-add"])

#         # bt_about = st.button("About Us")

#     if opt_men == "Login":
#         st.header("LOGIN🔐")
#         with st.form("form"):
#             email = st.text_input("Enter your email")
#             password = st.text_input("Enter your password",type="password")
#             btn = st.form_submit_button("Submit")
#         if btn:
#             if email == "" or password == "":
#                 st.error("Please fill all the fields ")
            
#             else:
#                 data = (email,password)
#                 logi = login_register.log(data)
#                 if logi:
#                     st.info("Login Successful")
#                     return True
#                 else:
#                     st.error("Please register yourself or enter valid email password")
#                     return False
                

#     elif opt_men == "Register":
#         st.header("REGISTER📋")
#         with st.form("form"):
#             user_name = st.text_input("Enter your name")
#             email = st.text_input("Enter your email")
#             password = st.text_input("Enter your password",type="password")
#             btn = st.form_submit_button("Submit")
        
#         if btn:
#             if user_name=="" or email == "" or password == "":
#                 st.error("Please fill the fields")

#             else:
#                 data=(user_name,email,password)
#                 res = login_register.reg(data)
#                 if res:
#                     st.info("Registration successful")
#                     st.info("You can login yourself")
#                 else:
#                     st.info("Registration failed")



import streamlit as st
from streamlit_option_menu import option_menu
import login_register as login_register  # Aapki DB file

# def opt_menu():
#     with st.sidebar:
#         opt_men = option_menu("Account", ["Login", "Register"], icons=["box-arrow-in-right", "person-add"])

def reg_log(opt_men):
    if opt_men == "Login":
        st.header("LOGIN🔐")
        with st.form("form"):
            email = st.text_input("Enter your email")
            password = st.text_input("Enter your password", type="password")
            btn = st.form_submit_button("Submit")
        
        if btn:
            if email == "" or password == "":
                st.error("Please fill all the fields ")
            else:
                data = (email, password)
                logi = login_register.log(data)
                
                if logi:
                    st.info("Login Successful")
                    
                    # --- YEH HAI ASLI CHANGE ---
                    # Return karne ki jagah, state set karo
                    st.session_state['logged_in'] = True
                    st.session_state['user_email'] = email
                    st.rerun()  # Page ko turant refresh karo
                    # --- Yahaan tak ---
                else:
                    st.error("Please register yourself or enter valid email password")
                    st.session_state['logged_in'] = False # Optional

    elif opt_men == "Register":
        st.header("REGISTER📋")
        # Register ka form key alag hona chahiye
        with st.form("form_register"): 
            user_name = st.text_input("Enter your name")
            email = st.text_input("Enter your email")
            password = st.text_input("Enter your password", type="password")
            btn = st.form_submit_button("Submit")
        
        if btn:
            if user_name=="" or email == "" or password == "":
                st.error("Please fill the fields")
            else:
                data = (user_name, email, password)
                res = login_register.reg(data)
                if res:
                    st.success("Registration successful! Ab Login page se login karein.")
                else:
                    st.error("Registration failed (Shayad email pehle se hai)")