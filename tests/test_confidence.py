from services.chat_service import classify_confidence

def test_high_relevance_label():
    assert classify_confidence(0.70, 0.42)[0] == "high"

def test_medium_relevance_label():
    assert classify_confidence(0.50, 0.42)[0] == "medium"

def test_low_relevance_label():
    assert classify_confidence(0.30, 0.42)[0] == "low"

def test_threshold_boundary_is_medium():
    assert classify_confidence(0.42, 0.42)[0] == "medium"
