from .evaluation import QUESTIONS, DEMO_RESULTS, apply_low_score_fallback

def main():
    print("10-QUESTION EVALUATION SET")
    for i, item in enumerate(QUESTIONS, 1):
        label = "ANSWERABLE" if item.answer is not None else "NO ANSWER IN DOCUMENTS"
        print(f"{i:>2}. [{label}] {item.question}")

    print("\nPROMPT COMPARISON (illustrative manual labels)")
    print(f"{'Prompt version':<34} {'Hallucinated answers':>20} {'Refusals correct':>18}")
    print("-" * 75)
    for row in DEMO_RESULTS:
        print(f"{row['version']:<34} {row['hallucinated_answers']:>20} {row['correct_refusals']:>18}")

    print("\nLOW-SCORE FALLBACK")
    for score in (0.82, 0.31):
        fallback = apply_low_score_fallback(score)
        print(f"Retrieval score={score:.2f}: {fallback or 'Continue to answer from retrieved context.'}")

if __name__ == "__main__":
    main()
