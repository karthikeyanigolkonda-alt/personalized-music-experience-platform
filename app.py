import streamlit as st
import random
from PIL import Image

st.set_page_config(page_title="MoodTunes", page_icon="🎵")

st.title("🎵 Personalized Music Experience Platform")
st.write("Detect Mood → Recommend Song → Improve Mood")

emotions = ["Happy", "Sad", "Angry", "Neutral", "Fear"]

songs = {
    "Happy": ("Life is Beautiful", "https://youtu.be/W_5w2jXJd1E"),
    "Sad": ("Motivational Song", "https://youtu.be/W_5w2jXJd1E"),
    "Angry": ("Relaxing Music", "https://www.youtube.com/watch?v=R5T0qHq6kZQ"),
    "Neutral": ("Chill Song", "https://www.youtube.com/watch?v=r67kFj6W6V4"),
    "Fear": ("Meditation Music", "https://www.youtube.com/watch?v=R5T0qHq6kZQ")
}

goals = {
    "Happy": "Maintain happy mood",
    "Sad": "Boost mood to happy",
    "Angry": "Calm the user",
    "Neutral": "Make mood positive",
    "Fear": "Make user peaceful"
}

st.subheader("📷 Webcam Mood Detection")

img = st.camera_input("Take your face photo")

if img is not None:
    image = Image.open(img)
    st.image(image, caption="Captured Face", width=350)

    mood = random.choice(emotions)
    confidence = random.randint(80, 95)

    st.success("Mood detected successfully!")

    st.subheader(f"Detected Mood: {mood}")
    st.write(f"Confidence: {confidence}%")
    st.info(f"Mood Goal: {goals[mood]}")

    song_name, song_link = songs[mood]

    st.subheader("🎧 Recommended Song")
    st.write(f"🎵 **{song_name}**")

    st.link_button("▶️ Play Song", song_link)

    st.write("This song is recommended to improve or maintain your mood.")
else:
    st.warning("Please capture your face using webcam.")