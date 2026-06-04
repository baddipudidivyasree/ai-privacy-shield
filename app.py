import streamlit as st
import cv2

st.title("🛡️ PrivacyShield AI Dashboard")

col1, col2 = st.columns(2)

with col1:
    st.header("👁️ Video Feed")
    FRAME_WINDOW = st.image([])
    camera = cv2.VideoCapture(0)

with col2:
    st.header("📝 Meeting Notes")
    st.text_area("Live Transcript:", value="Waiting for speech...", height=300)

while True:
    _, frame = camera.read()
    if frame is not None:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        FRAME_WINDOW.image(frame)
    else:
        break
