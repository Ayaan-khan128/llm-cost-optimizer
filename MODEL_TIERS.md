# Model Tiers

## 1. Overview

The LLM Cost Optimizer groups models into three tiers:

- **Flagship:** Models intended for demanding workloads where capability is prioritized over cost.
- **Mid:** Models intended to balance capability and cost.
- **Small:** Lower-cost models intended for simpler or cost-sensitive workloads.

These classifications are application-level recommendations. They are not official provider rankings or guarantees of equivalent model quality.

## 2. Configured Model Tiers

The following table reflects the current `MODEL_TIERS` configuration in `backend/cost_engine.py`.

| Provider | Flagship | Mid | Small |
|---|---|---|---|
| OpenAI | gpt-6.3-astra | gpt-6.2-sol | gpt-6-luna |
| Anthropic | claude-sonnet-5-5 | Not configured | claude-haiku-5-5 |
| Google | gemini-2.5-pro | Not configured | gemini-2.5-flash |
| Mistral | mistral-large-4 | Not configured | mistral-small-4 |
| DeepSeek | deepseek-v4-pro | Not configured | deepseek-flash |
| Together AI | glm-5.3 | Not configured | deepseek-v4.1-flash-1214 |

## 3. Tier Selection Rationale

### Flagship

Flagship models are treated as the higher-capability option within each provider's configured model list. They are suitable candidates for complex reasoning, advanced content generation, and demanding workloads.

### Mid

Mid-tier models represent a balance between capability and operating cost. OpenAI currently has one model configured in this category. Other providers have empty mid-tier lists.

### Small

Small models are treated as cost-conscious alternatives for simpler tasks, high-volume workloads, and applications where lower inference cost is important.

## 4. How the Application Uses Tiers

The backend stores model classifications in the `MODEL_TIERS` dictionary.

The `get_cheaper_models()` function uses this configuration to identify lower-cost model alternatives for a selected provider.

The cost engine then calculates estimated costs using the configured model pricing catalog.

Model recommendations should be validated against the workload's quality, latency, and reliability requirements before switching models.

## 5. Selection Considerations

Model selection should consider:

- Input and output token prices.
- Expected output quality.
- Reasoning and task complexity.
- Response latency.
- Context-window requirements.
- Provider availability and API compatibility.
- Prompt caching and batch-processing support.

A lower-priced model is not automatically a suitable replacement for a flagship model. Application owners should evaluate output quality before making production changes.

## 6. Sources and Verification

Provider documentation:

- OpenAI: https://developers.openai.com/api/docs/models
- Anthropic: https://docs.anthropic.com/en/docs/about-claude/models/overview
- Google Gemini: https://ai.google.dev/gemini-api/docs/models
- Mistral: https://docs.mistral.ai/getting-started/models/
- DeepSeek: https://api-docs.deepseek.com/
- Together AI: https://docs.together.ai/

**Verification note:** These links are provider documentation references, not proof that every configured model identifier is currently available or that the tier assignments are officially endorsed. Verify model identifiers and API availability before production use.

## 7. Current Limitations

- Some providers do not yet have a configured mid-tier model.
- Tier classifications are manually maintained.
- The application does not automatically benchmark model quality.
- Recommendations are based on configured pricing and tier information, not live performance measurements.
- Model availability and pricing can change, so the catalog requires periodic review.