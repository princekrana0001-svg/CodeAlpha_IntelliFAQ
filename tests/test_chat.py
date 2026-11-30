def test_fallback_text_exists():
    from services.chat_service import FALLBACK
    assert "couldn't find" in FALLBACK
