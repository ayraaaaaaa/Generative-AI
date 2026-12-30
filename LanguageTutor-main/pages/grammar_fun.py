import streamlit as st
import openai

from openai import OpenAI
client = OpenAI(api_key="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")


def generate_exercise():
    # Using OpenAI to generate a grammar exercise
    completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      messages=[
      {"role": "system", "content": "You are a DATA SCIENCE teacher. your job is to tech people data science, via fun and interesting short exercises by sharing with them some fill in the blanks . Please give one question only"},
      {"role": "user", "content": "Create an informative data science exercise (fill in the blanks or multiple choice) based on English language. Please give one question only"}
      ]
    )
    print(completion.choices[0].message.content)
    return completion.choices[0].message.content.strip()

def check_answer(question, user_answer):
    # Using OpenAI to check the user's answer and provide feedback
    completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      messages=[
      {"role": "system", "content": "You are a  DATA SCIENCE teacher. your job is to tech people  DATA SCIENCE. you will be give a question and an answer, both by the user. you have to evaluate it and share feedback. please be supportive and helpful."},
      {"role": "user", "content": f"Question: {question}\nAnswer: {user_answer}\nEvaluate the correctness of the answer and provide feedback:"}
      ]
    )
    print(completion.choices[0].message.content)
    return completion.choices[0].message.content.strip()



def app():
    st.header(' DATA SCIENCE')
    st.write('Sharpen your skills with these exercises.')

    # State management for exercise generation and user input
    if 'exercise' not in st.session_state:
        st.session_state.exercise = None
    if 'user_response' not in st.session_state:
        st.session_state.user_response = ''

    # Generate exercise button
    if st.button('Start'):
        st.session_state.exercise = generate_exercise()
    
    if st.session_state.exercise:
        st.subheader('Exercise:')
        st.write(st.session_state.exercise)

        # User input for response
        user_response = st.text_input('Your answer:', key="response")

        if st.button('Check Answer'):
            if user_response:
                st.session_state.user_response = user_response
                feedback = check_answer(st.session_state.exercise, user_response)
                st.subheader('Feedback on Your Answer:')
                st.write(feedback)
            else:
                st.error("Please enter an answer before checking.")
