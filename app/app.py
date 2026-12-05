import streamlit as st

st.title("Plotwise")
st.write("Find movies by how they feel, without spoilers.")
mood = st.text_input("How do you want to feel?")
if mood:
    st.write("You typed:", mood)
