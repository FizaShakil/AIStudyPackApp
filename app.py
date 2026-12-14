
import streamlit as st

from utils.prompts import create_study_prompt
from utils.gemini import generate_study_pack


# --------------------------------
# 1. APPLICATION CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Study Pack Generator",
    page_icon="📚",
    layout="wide"
)

st.title("AI Study Pack Generator")

st.write(
    "Generate personalized study notes, "
    "flashcards, MCQs and summaries using AI."
)


# --------------------------------
# 2. INPUT LIMITS
# --------------------------------

MAX_SUBJECT_LENGTH = 100
MAX_TOPIC_LENGTH = 500
MAX_MCQ_COUNT = 20


# --------------------------------
# 3. USER INPUT FORM
# --------------------------------

with st.form("study_form"):

    subject = st.text_input(
        "Enter Subject",
        placeholder="e.g. Computer Science",
        max_chars=MAX_SUBJECT_LENGTH
    )

    topic = st.text_area(
        "Enter Topic",
        placeholder="e.g. Python Functions",
        max_chars=MAX_TOPIC_LENGTH,
        height=100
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
        max_value=MAX_MCQ_COUNT,
        value=10
    )

    generate_button = st.form_submit_button(
        "Generate Study Pack"
    )


# --------------------------------
# 4. INPUT VALIDATION
# --------------------------------

if generate_button:

    # Remove unnecessary spaces
    subject = subject.strip()
    topic = topic.strip()

    # Check empty subject
    if not subject:

        st.warning("Please enter a subject.")

    # Check empty topic
    elif not topic:

        st.warning("Please enter a topic.")

    # Check subject length
    elif len(subject) > MAX_SUBJECT_LENGTH:

        st.error("Subject is too long.")

    # Check topic length
    elif len(topic) > MAX_TOPIC_LENGTH:

        st.error("Topic is too long.")

    # Check MCQ limit
    elif not 5 <= mcq_count <= MAX_MCQ_COUNT:

        st.error("MCQ count must be between 5 and 20.")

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

            # Generate study pack
            with st.spinner(
                "Generating your study pack..."
            ):

                result = generate_study_pack(
                    api_key,
                    prompt
                )

            # Display result
            if result:

                st.success(
                    "Your study pack is ready!"
                )

                st.markdown(result)

                # Download study pack
                st.download_button(
                    label="Download Study Pack",
                    data=result,
                    file_name="study_pack.md",
                    mime="text/markdown"
                )

            else:

                st.warning(
                    "Gemini returned an empty response. "
                    "Please try again."
                )

        except Exception as e:

            print(f"Generation error: {e}")

            st.error(
                "Something went wrong while generating "
                "your study pack. Please try again."
            )