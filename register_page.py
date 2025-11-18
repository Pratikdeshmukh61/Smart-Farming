import streamlit as st
from auth import register_user

def register_page():
    st.title("📝 Register")
    
    with st.form("register_form"):
        username = st.text_input("Choose a username")
        email = st.text_input("Email address")
        password = st.text_input("Choose a password", type="password")
        confirm_password = st.text_input("Confirm password", type="password")
        submit = st.form_submit_button("Register")
        
        if submit:
            if password != confirm_password:
                st.error("Passwords do not match!")
            else:
                if register_user(username, password, email):
                    st.success("Registration successful! Please log in.")
                    st.session_state['registered'] = True
                else:
                    st.error("Username already exists. Please choose another one.")
    
    st.write("Already have an account? Login [here](/Login)")

if __name__ == "__main__":
    register_page()
