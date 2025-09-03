import streamlit as st 

st.write("""
         # My first app
         Hello *World!*
         """)

x = st.text_input("Favourite Movie?")
st.write(f"Your favourite movie is: {x}") 

st.write("## This is a H2 title")

st.link_button("Profile", url="/profile")
st.link_button("Dashboard", url="/dashboard")
