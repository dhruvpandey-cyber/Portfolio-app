import streamlit as st

col1, col2 = st.columns([1, 2])

with col1:
    st.image("my_photo.jpg")

with col2:
    st.title("Jane Doe")
    st.subheader("Machine Learning Engineer")
    st.write("I build cool things with Streamlit and Python.")