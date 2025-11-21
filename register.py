import streamlit as st

st.title("🔐 Register Page")

if "users" not in st.session_state:
    st.session_state.users = []

username = st.text_input("Enter Username")
password = st.text_input("Enter Password", type="password")
btn = st.button("Register")

if btn:
    if username == "" or password == "":
        st.error("Bro, fill both fields 😅")
    else:
        st.session_state.users.append({"user": username, "pass": password})
        st.success(f"User '{username}' registered successfully!")

st.write("### Registered Users:")
st.write(st.session_state.users)
