from src.citations import Chunk, format_context, extract_citations, validate_citations

def test_context_has_source_format():
    chunks = [Chunk("leave_policy.pdf", 4, "12 casual leaves.")]
    assert format_context(chunks) == "[Source: leave_policy.pdf, Page 4] 12 casual leaves."

def test_valid_citation_and_sources():
    chunks = [Chunk("leave_policy.pdf", 4, "12 casual leaves.")]
    result = validate_citations("12 casual leaves [leave_policy.pdf, p.4].", chunks)
    assert result["has_fake_citation"] is False
    assert result["sources"][0]["filename"] == "leave_policy.pdf"

def test_fake_citation_is_flagged():
    chunks = [Chunk("leave_policy.pdf", 4, "12 casual leaves.")]
    result = validate_citations("12 casual leaves [leave_policy.pdf, p.9].", chunks)
    assert result["has_fake_citation"] is True
    assert result["fake_citations"] == [{"filename": "leave_policy.pdf", "page": 9}]

def test_extract_multiple_citations():
    answer = "Fact A [a.pdf, p.1]. Fact B [b.pdf, p.2]."
    assert extract_citations(answer) == [("a.pdf", 1), ("b.pdf", 2)]
