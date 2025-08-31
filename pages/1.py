import streamlit as st
import time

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
    st.image("49a7883cb3f32cc3e98dd3a4ab554c2e.jpg",use_container_width=True)
    st.title("Am i a good boy?")
    selected = st.feedback(options = "thumbs",width="stretch")
    if selected is 1:
        st.balloons()
        time.sleep(2)
        st.switch_page("pages/2.py")
    elif selected is 0:
        st.switch_page("pages/3.py")
