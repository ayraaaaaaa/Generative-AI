
import streamlit as st
from pages import home, image_comprehension, grammar_fun, reading_translation

PAGES = {
    "Home": home,
    "Image Comprehension": image_comprehension,
    "DATA SCIENCE EXERCISES": grammar_fun,
    "SQL COMMANDS": reading_translation
}

def main():
    st.sidebar.title('Navigation')
    selection = st.sidebar.radio("Go to", list(PAGES.keys()))

    page = PAGES[selection]
    page.app()

if __name__ == "__main__":
    main()
