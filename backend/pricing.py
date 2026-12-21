
"""
LLM Cost Optimizer pricing catalog.

Currency: USD
Unit: USD per 1 million text tokens.
Prices checked: 18 December 2026.

Sources are recorded per provider.
"""

PRICING_SOURCES = {
    "openai": "https://developers.openai.com/api/docs/pricing",
    "anthropic": "https://platform.claude.com/docs/en/about-claude/pricing",
    "google": "https://cloud.google.com/model-garden/pricing",
    "mistral": "https://docs.mistral.ai/inference/pricing",
    "deepseek": "https://api-docs.deepseek.com/quick_start/pricing/",
    "together": "https://www.together.ai/pricing"
    
}

MODEL_PRICING = {

    "together": {
    "deepseek-v4.1-flash-1214": {
        "input": 0.24,
        "output": 0.96,
        "cached_input": 0.0048
    },
    "glm-5.3": {
        "input": 1.26,
        "output": 3.96,
        "cached_input": 0.234
    }
},

    "openai": {
    "gpt-6.3-astra": {
        "input": 8.00,
        "output": 40.00,
        "cached_input": 0.40
    },
    "gpt-6.2-sol": {
        "input": 2.00,
        "output": 10.00,
        "cached_input": 0.10
    },
    "gpt-6-luna": {
        "input": 0.10,
        "output": 0.50,
        "cached_input": 0.01
    }
},

    "anthropic": {
    "claude-sonnet-5-5": {
        "input": 2.00,
        "output": 10.00,
        "cached_input": 0.10,
        "cache_write_5m": 2.50,
        "cache_write_1h": 4.00
    },
    "claude-haiku-5-5": {
        "input": 0.10,
        "output": 0.50,
        "cached_input": 0.01,
        "input_over_100k": 0.50,
        "output_over_100k": 2.50,
        "cached_input_over_100k": 0.05,
        "cache_write_5m": 0.125,
        "cache_write_1h": 0.20,
        "cache_write_5m_over_100k": 0.625,
        "cache_write_1h_over_100k": 1.00
    }
},

    "google": {
    "gemini-2.5-pro": {
        "input": 1.25,
        "output": 10.00,
        "cached_input": 0.125,
        "input_over_200k": 2.50,
        "output_over_200k": 15.00,
        "cached_input_over_200k": 0.25
    },
    "gemini-2.5-flash": {
        "input": 0.30,
        "output": 2.50,
        "cached_input": 0.03
    }
},

    "mistral": {
    "mistral-large-4": {
        "input": 0.70,
        "output": 2.10,
        "cached_input": 0.07
    },
    "mistral-small-4": {
        "input": 0.15,
        "output": 0.60,
        "cached_input": 0.015
    }
},

    "deepseek": {
    "deepseek-v4-pro": {
        "input_peak": 1.32,
        "input_off_peak": 0.66,
        "output_peak": 3.96,
        "output_off_peak": 1.98,
        "cached_input_peak": 0.044,
        "cached_input_off_peak": 0.022
    },
    "deepseek-flash": {
        "input_peak": 0.30,
        "input_off_peak": 0.15,
        "output_peak": 1.20,
        "output_off_peak": 0.60,
        "cached_input_peak": 0.006,
        "cached_input_off_peak": 0.003
    }

    }
}
