from .citations import Chunk, format_context, validate_citations

def main():
    chunks = [
        Chunk("leave_policy.pdf", 4, "Employees get 12 casual leaves per year."),
        Chunk("leave_policy.pdf", 4, "Employees must submit a leave request to their manager."),
    ]
    context = format_context(chunks)
    answer = "Employees get 12 casual leaves per year [leave_policy.pdf, p.4]."
    result = validate_citations(answer, chunks)
    print("FORMATTED RETRIEVED CONTEXT")
    print(context)
    print("\nANSWER")
    print(result["answer"])
    print("\nSOURCES")
    for source in result["sources"]:
        print(f"- {source['citation']}")
    print(f"\nFake citation detected: {result['has_fake_citation']}")

    fake_answer = "Employees get 12 casual leaves [leave_policy.pdf, p.99]."
    fake_result = validate_citations(fake_answer, chunks)
    print("\nFAKE CITATION TEST")
    print(f"Fake citation detected: {fake_result['has_fake_citation']}")
    print(f"Invalid citations: {fake_result['fake_citations']}")

if __name__ == "__main__":
    main()
