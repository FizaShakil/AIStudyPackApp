import streamlit as st

from utils.prompts import create_study_prompt
from utils.gemini import generate_study_pack

# Page configuration
st.set_page_config(
    page_title="AI Study Pack Generator",
    page_icon="📚",
    layout="wide"
)

# Application title
st.title(" AI Study Pack Generator")

st.write(
    "Generate personalized study notes, "
    "flashcards, MCQs and summaries using AI."
)

# User input form
with st.form("study_form"):

    subject = st.text_input(
        "Enter Subject",
        placeholder="e.g. Computer Science"
    )

    topic = st.text_input(
        "Enter Topic",
        placeholder="e.g. Python Functions"
    )

    level = st.selectbox(
        "Education Level",
        ["School", "College", "University"]
    )

    difficulty = st.selectbox(
        "Difficulty Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    language = st.selectbox(
        "Select Language",
        ["English", "Urdu"]
    )

    mcq_count = st.slider(
        "Number of MCQs",
        min_value=5,
        max_value=20,
        value=10
    )

    generate_button = st.form_submit_button(
        "Generate Study Pack"
    )

# Generate study pack
if generate_button:

    if not subject.strip() or not topic.strip():
        st.warning("Please enter subject and topic.")

    else:

        try:
            # Get API key
            api_key = st.secrets["GEMINI_API_KEY"]

            # Create prompt
            prompt = create_study_prompt(
                subject,
                topic,
                level,
                difficulty,
                language,
                mcq_count
            )

            # Generate response
            with st.spinner("Generating your study pack..."):

                result = generate_study_pack(
                    api_key,
                    prompt
                )

            # Display response
            st.success("Your study pack is ready!")

            st.markdown(result)

            # Download generated study pack
            st.download_button(
                label="Download Study Pack",
                data=result,
                file_name="study_pack.md",
                mime="text/markdown"
            )

        except Exception as e:
            st.error(f"Something went wrong: {e}")