# Multi-Model Synthesizer

A proof-of-concept implementation of a hallucination-resistant decision support architecture.

## What It Does

Instead of relying on a single LLM, this system:

1. **Sends the same question to multiple models** independently
2. **Collects each model's response** without them influencing each other
3. **Passes all responses to a synthesizer model** that surfaces agreements, disagreements, and unique insights

This approach reduces the risk of single-model hallucinations by leveraging model diversity and making disagreements visible to the user.

## Architecture

```
User Question
     │
     ▼
┌─────────────┐     ┌─────────────┐
│ GPT-3.5     │     │ GPT-4o-mini │   ← Worker Models (parallel)
└──────┬──────┘     └──────┬──────┘
       │                   │
       └─────────┬─────────┘
                 ▼
         ┌──────────────┐
         │  Synthesizer  │             ← Surfaces agreements & disagreements
         └──────────────┘
                 │
                 ▼
         Final Output
```

## Getting Started

### 1. Install dependencies

```bash
pip3 install openai
```

### 2. Add your API key

Open `multi_model_synthesizer.py` and replace:

```python
API_KEY = "your-openai-api-key-here"
```

### 3. Run it

```bash
python3 multi_model_synthesizer.py
```

## Example Output

```
--- gpt-3.5-turbo ---
Hallucination in AI is a phenomenon where a model produces outputs
not grounded in its training data...

--- gpt-4o-mini ---
In NLP and generative models, hallucination refers to outputs that
are plausible-sounding but factually incorrect...

--- SYNTHESIZER ---
Key Similarities:
- Both define hallucination as incorrect/unrealistic model output
- Both acknowledge it as a trust and reliability challenge

Key Differences:
- GPT-3.5 mentions overfitting as a cause; GPT-4o-mini does not
- GPT-4o-mini provides concrete examples; GPT-3.5 stays abstract

Flagged:
- Unique to GPT-3.5: overfitting and limited training data as causes
- Unique to GPT-4o-mini: image generation examples, mitigation research
```

## Motivation

This project was inspired by research showing that aggregating multiple
reasoning paths improves LLM output reliability. Single-model prompting
is brittle — it hallucinates, produces inconsistent results, and gives
users no signal about confidence or uncertainty.

By using multiple models and surfacing disagreement, this system makes
AI outputs more transparent and trustworthy.

## Future Extensions

- Add a decomposer step to break complex questions into sub-problems
- Support more model providers via LiteLLM
- Add domain-specific use cases (tax/compliance, healthcare)
- Build a simple frontend to display responses side by side
- Add an evaluation layer to measure hallucination reduction

## Tech Stack

- Python 3
- OpenAI API
- GPT-3.5-turbo + GPT-4o-mini as worker models