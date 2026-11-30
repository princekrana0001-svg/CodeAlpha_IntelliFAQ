def validate_faq(question, answer):
    if not question or not question.strip():
        return "Question is required."
    if not answer or not answer.strip():
        return "Answer is required."
    if len(question) > 500 or len(answer) > 3000:
        return "Question or answer is too long."
    return None
