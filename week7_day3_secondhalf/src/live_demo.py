"""Optional live Groq call; offline tasks do not depend on this module."""
import os
from dotenv import load_dotenv
from groq import Groq
from .citations import Chunk, format_context
from .prompts import build_prompt

def main():
    load_dotenv()
    key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL")
    if not key or key == "put_your_key_here" or not model:
        raise SystemExit("Set GROQ_API_KEY and GROQ_MODEL in .env first.")
    chunks = [Chunk("leave_policy.pdf", 4, "Employees get 12 casual leaves per year.")]
    context = format_context(chunks)
    question = input("Ask a question about the sample leave policy: ")
    prompt = build_prompt("strict_citation", context, question)
    client = Groq(api_key=key)
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
