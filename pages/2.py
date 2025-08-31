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
    st.image("https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExZmpxNHc2NGVpZ2xjaXkyZnJid3B2cDBnMnhhb3VkaDFqNTl5bDJ2YiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/l3q2tzon8OCC7BqmY/giphy.gif",use_container_width=True)
    st.audio("WhatsApp Audio 2025-08-31 at 4.14.21 PM.mp4", format="audio/mp4", loop=True,autoplay=True)
    lyrics = """And it's you and me in the summertime
    We'll be hand-in-hand down in the park
    With a squeeze and a sigh
    And that twinkle in your eye
    And all the sunshine banishes the dark..."""
    def stream_data():
        for word in lyrics.split(" "):
            yield word + " "
            time.sleep(0.01)
    st.write_stream(stream_data)
    st.toast("Yipieeeeeeeeeeeeeeeeeeeee", icon="😍")
    time.sleep(0.5)
    st.toast("hellll yeaaaaaaah!!!!", icon="😍")
    time.sleep(0.5)
    st.toast("that's so amazing!", icon="😍")
    time.sleep(0.5)
    st.toast("you make me sooo happy!", icon="😍")
    time.sleep(0.5)
    st.toast("Yayayayayayayayayayay!", icon="😍")
