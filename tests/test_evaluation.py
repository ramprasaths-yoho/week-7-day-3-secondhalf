from src.evaluation import QUESTIONS, DEMO_RESULTS, apply_low_score_fallback, second_llm_verification_prompt
from src.prompts import build_prompt

def test_ten_questions_seven_answerable_three_unanswerable():
    assert len(QUESTIONS) == 10
    assert sum(q.answer is not None for q in QUESTIONS) == 7
    assert sum(q.answer is None for q in QUESTIONS) == 3

def test_three_prompt_versions():
    for version in ("basic", "context_only", "strict_citation"):
        assert "Question:" in build_prompt(version, "context", "question")

def test_low_score_fallback():
    assert apply_low_score_fallback(0.2)
    assert apply_low_score_fallback(0.9) is None

def test_demo_comparison_has_three_versions():
    assert len(DEMO_RESULTS) == 3
    assert DEMO_RESULTS[-1]["hallucinated_answers"] == 0

def test_second_llm_prompt_contains_context_and_answer():
    prompt = second_llm_verification_prompt("policy text", "answer text")
    assert "policy text" in prompt and "answer text" in prompt
