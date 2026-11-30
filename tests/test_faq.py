def test_faq_validation():
    from utils.validators import validate_faq
    assert validate_faq("Question?", "Answer") is None
    assert validate_faq("", "Answer") is not None
    assert validate_faq("Question?", "") is not None
