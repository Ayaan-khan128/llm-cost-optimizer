# Pricing Sources — LLM Cost Optimizer

## 1. Pricing Methodology

All prices in the current pricing catalog are expressed in USD per one million text tokens (MTok).

The cost engine uses separate input, output, and cached-input rates where supported. DeepSeek also uses peak and off-peak rates.

Prices are estimates based on the configured catalog and may change when providers update their pricing.

**Pricing review date:** 21 December 2026.

## 2. Official Provider Sources

| Provider | Official Pricing Source |
|---|---|
| OpenAI | https://developers.openai.com/api/docs/pricing |
| Anthropic | https://platform.claude.com/docs/en/about-claude/pricing |
| Google Gemini | https://ai.google.dev/gemini-api/docs/pricing |
| Mistral | https://docs.mistral.ai/inference/pricing |
| DeepSeek | https://api-docs.deepseek.com/quick_start/pricing/ |
| Together AI | https://www.together.ai/pricing |

## 3. Configured Model Pricing

### OpenAI

| Model | Input | Output | Cached Input |
|---|---:|---:|---:|
| GPT-6.3 Astra | $8.00 | $40.00 | $0.40 |
| GPT-6.2 Sol | $2.00 | $10.00 | $0.10 |
| GPT-6 Luna | $0.10 | $0.50 | $0.01 |

Source: OpenAI API Pricing.

### Anthropic

| Model | Input | Output | Cached Input |
|---|---:|---:|---:|
| Claude Sonnet 5.5 | $2.00 | $10.00 | $0.10 |
| Claude Haiku 5.5 | $0.10 | $0.50 | $0.01 |

Additional cache-write rates:

| Model | 5-minute write | 1-hour write |
|---|---:|---:|
| Claude Sonnet 5.5 | $2.50 | $4.00 |
| Claude Haiku 5.5 | $0.125 | $0.20 |

Haiku also has separate configured long-context rates above 100,000 input tokens.

Source: Anthropic Pricing Documentation.

### Google Gemini

| Model | Input | Output | Cached Input |
|---|---:|---:|---:|
| Gemini 2.5 Pro | $1.25 | $10.00 | $0.125 |
| Gemini 2.5 Flash | $0.30 | $2.50 | $0.03 |

Gemini 2.5 Pro has separate configured rates above 200,000 input tokens.

**Availability note:** Gemini 2.5 models have had access restrictions for newer projects. Verify model availability before using these entries for live estimates. The catalog should be migrated to currently supported Gemini models for a production release.

Source: Google Gemini Developer API Pricing.

### Mistral

| Model | Input | Output | Cached Input |
|---|---:|---:|---:|
| Mistral Large 4 | $0.70 | $2.10 | $0.07 |
| Mistral Small 4 | $0.15 | $0.60 | $0.015 |

Source: Mistral API Pricing.

### DeepSeek

| Model | Input (Peak) | Input (Off-peak) | Output (Peak) | Output (Off-peak) |
|---|---:|---:|---:|---:|
| DeepSeek V4 Pro | $1.32 | $0.66 | $3.96 | $1.98 |
| DeepSeek Flash | $0.30 | $0.15 | $1.20 | $0.60 |

Cached-input rates:

| Model | Peak | Off-peak |
|---|---:|---:|
| DeepSeek V4 Pro | $0.044 | $0.022 |
| DeepSeek Flash | $0.006 | $0.003 |

Source: DeepSeek API Pricing.

### Together AI

| Model | Input | Output | Cached Input |
|---|---:|---:|---:|
| DeepSeek V4.1 Flash 1214 | $0.24 | $0.96 | $0.0048 |
| GLM 5.3 | $1.26 | $3.96 | $0.234 |

Source: Together AI Pricing.

## 4. Pricing and Calculation Assumptions

- The standard cost calculation uses the configured input and output token rates.
- Cached-input pricing is applied only to eligible cached tokens.
- Anthropic cache-write pricing is handled separately from cache-hit pricing.
- DeepSeek peak and off-peak rates are selected according to the configured pricing period.
- Long-context pricing rules are applied to the supported models in the catalog.
- Provider-specific batch discounts are configured separately in the cost engine.
- Meterline committed capacity is modeled as an assumed 20% discount on eligible costs.

## 5. Important Limitations

- Provider prices can change without notice.
- Prices may vary by API, service tier, region, and processing mode.
- The configured catalog does not represent every available model or pricing tier.
- The current Google Gemini model entries require an availability review.
- OpenAI cache-write prices are not separately modeled in the current catalog.
- These figures are estimates, not guaranteed invoices.

For production use, the pricing catalog should be reviewed regularly against the official provider documentation.