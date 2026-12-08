"""Citation formatting, extraction, and validation."""
from __future__ import annotations
import re
from dataclasses import dataclass
from typing import Iterable

CITATION_RE = re.compile(r"\[([^\[\],]+\.pdf),\s*p\.(\d+)\]", re.IGNORECASE)

@dataclass(frozen=True)
class Chunk:
    filename: str
    page: int
    text: str

    @property
    def citation(self) -> str:
        return f"[{self.filename}, p.{self.page}]"

    def formatted(self) -> str:
        return f"[Source: {self.filename}, Page {self.page}] {self.text}"

def format_context(chunks: Iterable[Chunk]) -> str:
    return "\n\n".join(chunk.formatted() for chunk in chunks)

def extract_citations(answer: str) -> list[tuple[str, int]]:
    return [(filename.strip(), int(page)) for filename, page in CITATION_RE.findall(answer)]

def validate_citations(answer: str, chunks: Iterable[Chunk]) -> dict:
    allowed = {(c.filename, c.page) for c in chunks}
    found = extract_citations(answer)
    fake = [(name, page) for name, page in found if (name, page) not in allowed]
    valid = [(name, page) for name, page in found if (name, page) in allowed]
    sources = [
        {"filename": name, "page": page, "citation": f"[{name}, p.{page}]"}
        for name, page in dict.fromkeys(valid)
    ]
    return {
        "answer": answer,
        "citations": [{"filename": n, "page": p, "valid": (n, p) in allowed} for n, p in found],
        "fake_citations": [{"filename": n, "page": p} for n, p in fake],
        "has_fake_citation": bool(fake),
        "sources": sources,
    }
