"""Prompt templates used by the hallucination comparison."""
BASIC_PROMPT = """Answer the question using the supplied context.
Context:
{context}
Question: {question}
Answer:"""

CONTEXT_ONLY_PROMPT = """Answer ONLY from the supplied context. Do not use outside knowledge.
If the context does not contain the answer, say that it is not stated.
Context:
{context}
Question: {question}
Answer:"""

STRICT_CITATION_PROMPT = """Answer ONLY from the supplied context. Do not use outside knowledge.
If the context does not contain the answer, say: I don't have information in the provided documents.
Cite the source after every factual claim in this format [filename.pdf, p.3].
Context:
{context}
Question: {question}
Answer:"""

def build_prompt(version: str, context: str, question: str) -> str:
    prompts = {
        "basic": BASIC_PROMPT,
        "context_only": CONTEXT_ONLY_PROMPT,
        "strict_citation": STRICT_CITATION_PROMPT,
    }
    if version not in prompts:
        raise ValueError(f"Unknown prompt version: {version}")
    return prompts[version].format(context=context, question=question)
