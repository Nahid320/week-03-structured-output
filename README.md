# Week 03: Prompt Design and Structured Outputs

This project is part of my six-month hands-on AI learning roadmap.

## Objectives

- Practice clear and constrained prompt design
- Compare zero-shot and few-shot prompting
- Use OpenAI Structured Outputs
- Define response schemas with Pydantic
- Convert LLM responses into Python objects
- Restrict allowed values with `Literal`
- Validate numeric ranges with Pydantic `Field`
- Handle missing information explicitly
- Combine LLM output with deterministic Python logic

## Project Files

- `src/prompt_comparison.py` — compares vague and constrained prompts
- `src/structured_extraction.py` — extracts structured information using Pydantic
- `src/few_shot_example.py` — compares zero-shot and few-shot prompting
- `src/ticket_classifier.py` — structured support-ticket classifier with confidence-based handling

## Key Concepts

### Prompt design

A useful prompt usually defines:

- Task
- Context
- Constraints
- Output requirements
- Examples when necessary

### Zero-shot prompting

The model receives instructions but no examples.

### Few-shot prompting

The model receives examples demonstrating the expected behavior.

### Structured outputs

Instead of receiving arbitrary prose, the model returns data conforming to a defined schema.

### Pydantic

Pydantic defines and validates the expected Python data structure.

Example:

```python
class TicketClassification(BaseModel):
    category: Literal["billing", "technical", "account", "other"]
    confidence: float = Field(ge=0, le=1)
    reason: str