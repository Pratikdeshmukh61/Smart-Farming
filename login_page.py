import streamlit as st
from auth import verify_user

def login_page():
    # Add white container div
    st.markdown("""
    <div style="background: white; padding: 40px; border-radius: 15px; box-shadow: rgba(0, 0, 0, 0.1) 0px 4px 12px;">
    """, unsafe_allow_html=True)
    
    st.title("🔑 Login")
    
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")
        
        if submit:
            if verify_user(username, password):
                st.session_state['logged_in'] = True
                st.session_state['username'] = username
                st.success("Logged in successfully!")
                st.experimental_rerun()
            else:
                st.error("Invalid username or password")
    
    st.write("Don't have an account? Register [here](/Register)")
    
    # Close the white container div
    st.markdown("""
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    login_page()
