# Prompts and AI Usage

## 1. Purpose

The LLM Cost Optimizer is designed to help users understand and reduce their LLM inference costs.

An AI-powered intake feature is planned to let users describe their workload in plain English. The system will convert that description into structured workload data that can be reviewed and edited before cost analysis.

## 2. Planned AI Intake Workflow

1. User describes their LLM workload in plain English.
2. The backend sends the description to an LLM.
3. The LLM returns structured JSON matching a predefined schema.
4. The backend validates the response.
5. The user reviews and edits the extracted values.
6. Validated workload data is passed to the deterministic cost engine.

## 3. Current Implementation Status

The current application uses deterministic backend logic for workload validation, cost calculation, and optimization recommendations.

The natural-language AI intake integration has not yet been implemented or tested. Therefore, no production AI prompt, successful LLM response, or prompt iteration is claimed at this stage.

The following sections document the planned prompt design and validation strategy.

## 4. Planned System Prompt

```text
You are a workload intake assistant for an LLM cost optimization platform.

Your task is to convert a user's plain-English description of their LLM usage into structured workload information.

Extract only information explicitly provided or reasonably inferable from the description.

Do not invent token counts, provider choices, model names, monthly request volumes, or quality requirements.

If an important value is missing, return null and identify it as requiring user input.

Return only valid JSON matching the requested schema.

Do not provide pricing calculations. The deterministic backend cost engine is responsible for all cost calculations.
```

## 5. Planned Structured Output Schema

The proposed output format is:

```json
{
  "task_type": "content_generation",
  "provider": "openai",
  "model": "gpt-6.2-sol",
  "input_tokens": 100000,
  "output_tokens": 20000,
  "requests_per_month": 10000,
  "quality_requirement": "medium",
  "missing_fields": []
}
```

The values above are illustrative examples of the proposed format, not an actual LLM response.

## 6. Validation Strategy

The backend will validate AI-generated data before using it.

Planned validation rules:

- Provider must belong to the supported provider list.
- Model name must not be empty.
- Token counts must be non-negative integers.
- Monthly request volume must be a non-negative integer.
- Quality requirement must use an allowed value.
- Missing or invalid fields must be returned to the user for correction.
- The AI response must never directly control cost calculations.

If AI parsing or validation fails, users should be able to enter workload details manually.

## 7. Prompt Iteration and Improvement Plan

The prompt design is intended to reduce ambiguous or incomplete workload extraction.

Planned improvements include:

**Iteration 1 — Basic extraction**

Extract provider, model, input tokens, and output tokens from a natural-language description.

**Iteration 2 — Missing information handling**

Identify missing fields instead of inventing values. Ask the user to supply missing information.

**Iteration 3 — Structured output**

Require valid JSON matching the expected schema to simplify backend validation.

**Iteration 4 — Reliability and fallback**

Handle malformed responses, unsupported providers, and invalid values. Allow users to continue with manual workload entry if AI processing fails.

### Testing Status

These iterations are planned improvements, not completed experiments. No comparative prompt testing or measured accuracy results are currently available.

## 8. Responsible AI Usage

- AI is used only for workload interpretation.
- All cost calculations remain deterministic.
- AI-generated values must be validated.
- Users retain control over extracted workload information.
- The application should not expose API keys or other secrets to the frontend.
- AI-generated output must never be treated as trusted input without validation.