"""
Multi-Model Synthesizer
-----------------------
A proof-of-concept implementation of a hallucination-resistant
decision support architecture.

How it works:
1. A question is sent to multiple LLM models independently
2. Each model answers without seeing the other's response
3. A synthesizer model reads all responses and surfaces
   key similarities, differences, and unique insights

This mirrors the core architecture of multi-model reasoning systems
designed to reduce single-model hallucinations and improve output reliability.
"""

from openai import OpenAI

# --- Configuration ---
API_KEY = "your-openai-api-key-here"
WORKER_MODELS = ["gpt-3.5-turbo", "gpt-4o-mini"]
SYNTHESIZER_MODEL = "gpt-4o-mini"

client = OpenAI(api_key="your-openai-api-key-here")


def ask_model(model: str, question: str) -> str:
    """Send a question to a single model and return its response."""
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content


def synthesize(question: str, responses: dict) -> str:
    """
    Send all model responses to a synthesizer model.
    The synthesizer surfaces agreements, disagreements, and unique insights.
    """
    formatted_responses = "\n\n".join(
        f"{model}:\n{answer}" for model, answer in responses.items()
    )

    synthesis_prompt = f"""
Multiple AI models answered the same question: "{question}"

Here are their responses:

{formatted_responses}

Please do the following:
1. Summarize the key points all models agreed on
2. Highlight the key differences between the responses
3. Flag anything one model mentioned that the others missed
Keep your response clear and structured.
"""

    response = client.chat.completions.create(
        model=SYNTHESIZER_MODEL,
        messages=[
            {"role": "user", "content": synthesis_prompt}
        ]
    )
    return response.choices[0].message.content


def run(question: str):
    """Run the full multi-model pipeline for a given question."""
    print(f"\n{'='*60}")
    print(f"Question: {question}")
    print(f"{'='*60}")

    # Step 1: Collect responses from each worker model
    responses = {}
    for model in WORKER_MODELS:
        print(f"\n--- {model} ---")
        answer = ask_model(model, question)
        responses[model] = answer
        print(answer)

    # Step 2: Synthesize all responses
    print(f"\n--- SYNTHESIZER ({SYNTHESIZER_MODEL}) ---")
    synthesis = synthesize(question, responses)
    print(synthesis)


if __name__ == "__main__":
    question = "What is a hallucination in AI?"
    run(question)