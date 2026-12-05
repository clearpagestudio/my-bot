from app.router import route


def test_code_goes_to_coder():
    assert route("I got an error in my code")["helper"] == "coder"


def test_summary_goes_to_summarizer():
    assert route("give me a summary")["helper"] == "summarizer"


def test_unknown_goes_to_general():
    assert route("hello there")["helper"] == "general"


def test_model_name_is_picked_up():
    plan = route("claude what is this")
    assert plan["model"] == "claude"
    assert plan["text"] == "what is this"
