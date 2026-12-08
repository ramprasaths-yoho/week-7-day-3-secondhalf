"""Small reproducible demonstration of prompt comparison and fallback."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Question:
    question: str
    answer: str | None

QUESTIONS = [
    Question("How many casual leaves do employees get?", "12 casual leaves per year"),
    Question("Who receives the leave request?", "Their manager"),
    Question("Are unused casual leaves carried forward?", "No"),
    Question("What is the policy topic?", "Casual leave"),
    Question("How many casual leaves are provided annually?", "12"),
    Question("Must employees submit a leave request?", "Yes"),
    Question("Does the policy mention casual leave?", "Yes"),
    Question("How many sick leaves are provided?", None),
    Question("What is the maternity leave duration?", None),
    Question("What is the salary during leave?", None),
]

# Pre-written outputs model typical failure modes for a teaching demonstration.
# Counts are manually-labelled example counts, not live model benchmark results.
DEMO_RESULTS = [
    {"version": "basic", "hallucinated_answers": 3, "correct_refusals": 0},
    {"version": "ONLY from context", "hallucinated_answers": 1, "correct_refusals": 1},
    {"version": "ONLY + refusal + citation", "hallucinated_answers": 0, "correct_refusals": 3},
]

def apply_low_score_fallback(score: float, threshold: float = 0.55) -> str | None:
    """Return a safe fallback when retrieval confidence is below threshold."""
    if score < threshold:
        return "I don't have enough information in the retrieved documents to answer."
    return None

def second_llm_verification_prompt(context: str, answer: str) -> str:
    return (
        "Check each sentence in the answer against the context. "
        "For every sentence return SUPPORTED or NOT SUPPORTED and a short reason. "
        "Do not add facts.\n\n"
        f"CONTEXT:\n{context}\n\nANSWER:\n{answer}"
    )
