import streamlit as st

# Hide the sidebar
st.markdown(
    """
    <style>
    .css-1d391kg {display: none;}
    .css-1rs6os {display: none;}
    .css-17ziqus {display: none;}
    [data-testid="stSidebar"] {display: none;}
    </style>
    """,
    unsafe_allow_html=True
)

with st.container(horizontal_alignment="center", vertical_alignment="center"):
    st.image("https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExYzUwazFlYm0xNWNreXZod2lvbDBnM29iMTdnZHloYjFrY2N6bGVqcyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/92YG8KKSjYhMc/giphy.gif",use_container_width=True,caption="Haiiiiiiiiiiiiiiiii✨✨✨✨✨✨✨")
    if st.button("Enter"):
            st.switch_page("pages/1.py")
