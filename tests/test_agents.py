from app.agents.graph import classify_intent

def test_intent_classification_exists():
    assert callable(classify_intent)
