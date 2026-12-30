import streamlit as st
import numpy as np
import sounddevice as sd
import wave
import base64
import os
from openai import OpenAI


client = OpenAI(api_key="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")



# 🔹 Speech to Text
def speech_to_text(file_path):
    with open(file_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file
        )
    return transcription.text


# 🔹 Generate AI Image
def generate_ai_image():
    result = client.images.generate(
        model="dall-e-2",
        prompt="A futuristic scene representing Artificial Intelligence and Machine Learning, robots, neural networks, glowing data",
        size="1024x1024"
    )
    return result.data[0].b64_json


# 🔹 Generate Ideal Description
def generate_model_description():
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an IELTS examiner."
            },
            {
                "role": "user",
                "content": "Give a high-quality band-8 level description of a futuristic AI and ML image with rich vocabulary."
            }
        ]
    )
    return response.choices[0].message.content


# 🔹 Compare User vs Model
def compare_descriptions(model_desc, user_desc):
    st.subheader("📌 Model Answer")
    st.write(model_desc)

    st.subheader("🧑 Your Answer")
    st.write(user_desc)

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an IELTS examiner. Evaluate the user's spoken English based on grammar, vocabulary, and fluency. Give supportive feedback and a band score out of 9."
            },
            {
                "role": "user",
                "content": f"Model Answer: {model_desc}\nUser Answer: {user_desc}\nCompare and evaluate."
            }
        ]
    )

    st.subheader("📊 Feedback")
    st.write(completion.choices[0].message.content.strip())


# 🔹 Main App
def app():
    st.header("🎤 AI Image Speaking Practice")
    st.write("Describe the AI-generated image. You will speak for 10 seconds and get feedback.")

    # Session state
    if "image_generated" not in st.session_state:
        st.session_state.image_generated = False

    if "image_data" not in st.session_state:
        st.session_state.image_data = None

    # Start Button
    if st.button("Start"):
        st.session_state.image_generated = False

    # Generate & Show Image
    if not st.session_state.image_generated:
        img_base64 = generate_ai_image()
        st.session_state.image_data = img_base64
        st.session_state.image_generated = True

    if st.session_state.image_data:
        image_bytes = base64.b64decode(st.session_state.image_data)
        st.image(image_bytes, caption="Describe this AI-generated image")

        st.info("Click below and speak for 10 seconds")

        if st.button("🎤 Start Talking"):
            duration = 10
            sample_rate = 44100

            st.write("Recording... Speak now!")
            recording = sd.rec(int(duration * sample_rate),
                               samplerate=sample_rate,
                               channels=1,
                               dtype='int16')
            sd.wait()
            st.success("Recording complete!")

            # Save audio
            file_path = "output.wav"
            with wave.open(file_path, 'w') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sample_rate)
                wf.writeframes(recording.tobytes())

            # Convert speech to text
            user_text = speech_to_text(file_path)

            st.subheader("📝 Transcribed Speech")
            st.write(user_text)

            # Generate model answer
            model_text = generate_model_description()

            # Compare & Feedback
            compare_descriptions(model_text, user_text)


# Run app
if __name__ == "__main__":
    app()