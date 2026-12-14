def create_study_prompt(
    subject,
    topic,
    level,
    difficulty,
    language,
    mcq_count
):
    prompt = f"""
    You are an expert teacher and study material creator.

    Create a complete study pack using these details:

    Subject: {subject}
    Topic: {topic}
    Education Level: {level}
    Difficulty: {difficulty}
    Language: {language}
    Number of MCQs: {mcq_count}

    Generate the following sections:

    1. STUDY NOTES
    - Explain the topic in simple language.
    - Use clear headings and subheadings.
    - Include relevant examples.

    2. KEY CONCEPTS
    - List important concepts.
    - Explain each concept briefly.

    3. FLASHCARDS
    - Generate 5 question-answer flashcards.

    4. MULTIPLE CHOICE QUESTIONS
    - Generate exactly {mcq_count} MCQs.
    - Give 4 options for each question.
    - Identify the correct answer.
    - Provide a short explanation.

    5. SHORT QUESTIONS
    - Generate 5 short questions.
    - Provide answers.

    6. QUICK SUMMARY
    - Summarize the entire topic in easy language.

    7. STUDY PLAN
    - Provide a simple revision plan.

    Important instructions:
    - Use {language} throughout.
    - Match the selected difficulty.
    - Keep the explanations educational and accurate.
    - Use Markdown formatting.
    - Do not skip any section.
    - Don't use emojis. Make sure it's not looks like AI has generated it.
    - Keep the study pack concise and useful.
    - Avoid unnecessary repetition.
    - Do not generate excessively long explanations.
    - Respect the requested number of MCQs.
    """

    return prompt