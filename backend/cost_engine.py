
# LLM Cost Optimizer - Initial Pricing Configuration
# Prices are illustrative placeholders, NOT verified current provider prices.
# All prices are USD per 1 million tokens.

from pricing import MODEL_PRICING


def calculate_cost(
    provider,
    model,
    input_tokens,
    output_tokens,
    pricing_period="off_peak"
):
    """
    Calculate base LLM cost.
    Prices are USD per 1 million tokens.
    """

    if provider not in MODEL_PRICING:
        raise ValueError(f"Unsupported provider: {provider}")

    if model not in MODEL_PRICING[provider]:
        raise ValueError(f"Unsupported model: {model}")

    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("Token counts cannot be negative")

    pricing = MODEL_PRICING[provider][model]

    if provider == "deepseek":
       if pricing_period not in ("peak", "off_peak"):
        raise ValueError("Invalid DeepSeek pricing period")

       input_rate = pricing[f"input_{pricing_period}"]
       output_rate = pricing[f"output_{pricing_period}"]

    else:
     input_rate = pricing["input"]
     output_rate = pricing["output"]

    if (
        "input_over_100k" in pricing
        and input_tokens > 100_000
    ):
        input_rate = pricing["input_over_100k"]
        output_rate = pricing["output_over_100k"]

    elif (
        "input_over_200k" in pricing
        and input_tokens > 200_000
    ):
        input_rate = pricing["input_over_200k"]
        output_rate = pricing["output_over_200k"]
    input_cost = (input_tokens / 1_000_000) * input_rate
    output_cost = (output_tokens / 1_000_000) * output_rate

    total_cost = input_cost + output_cost

    return {
        "provider": provider,
        "model": model,
        "input_cost": round(input_cost, 6),
        "output_cost": round(output_cost, 6),
        "total_cost": round(total_cost, 6),
        "pricing_period": pricing_period if provider == "deepseek" else "standard"
    }



def calculate_cost_with_caching(
    provider,
    model,
    input_tokens,
    output_tokens,
    cached_input_tokens=0,
    cache_write_tokens=0,
    cache_write_ttl="5m",
    pricing_period="off_peak"
):
    """
    Calculate LLM cost using provider-specific cache pricing.

    Cached-read and cache-write tokens are separate portions
    of total input tokens.
    """

    if provider not in MODEL_PRICING:
        raise ValueError(f"Unsupported provider: {provider}")

    if model not in MODEL_PRICING[provider]:
        raise ValueError(f"Unsupported model: {model}")

    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("Token counts cannot be negative")

    if cached_input_tokens < 0 or cache_write_tokens < 0:
        raise ValueError("Cache token counts cannot be negative")

    if cached_input_tokens + cache_write_tokens > input_tokens:
        raise ValueError("Cached and cache-write tokens cannot exceed input tokens")

    pricing = MODEL_PRICING[provider][model]

    if provider == "deepseek":
        if pricing_period not in ("peak", "off_peak"):
            raise ValueError("Invalid DeepSeek pricing period")

        input_rate = pricing[f"input_{pricing_period}"]
        output_rate = pricing[f"output_{pricing_period}"]
        cached_rate = pricing[f"cached_input_{pricing_period}"]

    else:
        input_rate = pricing["input"]
        output_rate = pricing["output"]
        cached_rate = pricing.get("cached_input")

        if "input_over_100k" in pricing and input_tokens > 100_000:
            input_rate = pricing["input_over_100k"]
            output_rate = pricing["output_over_100k"]
            cached_rate = pricing["cached_input_over_100k"]

        elif "input_over_200k" in pricing and input_tokens > 200_000:
            input_rate = pricing["input_over_200k"]
            output_rate = pricing["output_over_200k"]
            cached_rate = pricing["cached_input_over_200k"]

    if cached_input_tokens and cached_rate is None:
        raise ValueError("Cached input pricing is unavailable for this model")

    if cache_write_tokens and provider != "anthropic":
        raise ValueError("Cache-write pricing is not configured for this provider")

    regular_input_tokens = input_tokens - cached_input_tokens - cache_write_tokens

    regular_input_cost = regular_input_tokens / 1_000_000 * input_rate

    cached_input_cost = (
        cached_input_tokens / 1_000_000 * cached_rate
        if cached_input_tokens else 0
    )

    cache_write_cost = 0

    if cache_write_tokens:
        if cache_write_ttl not in ("5m", "1h"):
            raise ValueError("Cache write TTL must be 5m or 1h")

        if input_tokens > 100_000 and model == "claude-haiku-5-5":
            write_rate = pricing[f"cache_write_{cache_write_ttl}_over_100k"]
        else:
            write_rate = pricing[f"cache_write_{cache_write_ttl}"]

        cache_write_cost = cache_write_tokens / 1_000_000 * write_rate

    output_cost = output_tokens / 1_000_000 * output_rate

    total_cost = (
        regular_input_cost
        + cached_input_cost
        + cache_write_cost
        + output_cost
    )

    return {
        "provider": provider,
        "model": model,
        "regular_input_cost": round(regular_input_cost, 6),
        "cached_input_cost": round(cached_input_cost, 6),
        "cache_write_cost": round(cache_write_cost, 6),
        "output_cost": round(output_cost, 6),
        "total_cost": round(total_cost, 6)
    }



BATCH_DISCOUNTS = {
    "openai": 0.50,
    "anthropic": 0.50
}


def apply_batch_discount(total_cost, provider):
    """
    Apply provider-specific batch API discounts.

    Only providers with verified batch pricing are eligible.
    """

    if total_cost < 0:
        raise ValueError("Total cost cannot be negative")

    if provider not in BATCH_DISCOUNTS:
        raise ValueError(
            f"Batch pricing is not configured for {provider}"
        )

    batch_discount = BATCH_DISCOUNTS[provider]

    discount_amount = total_cost * batch_discount
    discounted_cost = total_cost - discount_amount

    return {
        "provider": provider,
        "original_cost": round(total_cost, 6),
        "batch_discount": batch_discount,
        "discount_amount": round(discount_amount, 6),
        "final_cost": round(discounted_cost, 6)
    }




def apply_meterline_discount(total_cost, eligible=False):
    """
    Apply Meterline's fixed 20% committed-capacity discount.

    Only eligible committed-capacity workloads receive the discount.
    """

    if total_cost < 0:
        raise ValueError("Total cost cannot be negative")

    if not isinstance(eligible, bool):
        raise ValueError("Eligibility must be True or False")

    discount_rate = 0.20 if eligible else 0.0

    discount_amount = total_cost * discount_rate
    final_cost = total_cost - discount_amount

    return {
        "original_cost": round(total_cost, 6),
        "eligible": eligible,
        "discount_rate": discount_rate,
        "discount_amount": round(discount_amount, 6),
        "final_cost": round(final_cost, 6)
    }



MODEL_TIERS = {
    "openai": {
        "flagship": ["gpt-6.3-astra"],
        "mid": ["gpt-6.2-sol"],
        "small": ["gpt-6-luna"]
    },
    "anthropic": {
        "flagship": ["claude-sonnet-5-5"],
        "mid": [],
        "small": ["claude-haiku-5-5"]
    },
    "google": {
        "flagship": ["gemini-2.5-pro"],
        "mid": [],
        "small": ["gemini-2.5-flash"]
    },
    "mistral": {
        "flagship": ["mistral-large-4"],
        "mid": [],
        "small": ["mistral-small-4"]
    },
    "deepseek": {
        "flagship": ["deepseek-v4-pro"],
        "mid": [],
        "small": ["deepseek-flash"]
    },
    "together": {
        "flagship": ["glm-5.3"],
        "mid": [],
        "small": ["deepseek-v4.1-flash-1214"]
    }
}




def get_cheaper_models(provider, current_model):
    if provider not in MODEL_TIERS:
        raise ValueError(f"Unsupported provider: {provider}")

    all_models = MODEL_TIERS[provider]

    current_tier = None
    for tier, models in all_models.items():
        if current_model in models:
            current_tier = tier
            break

    if current_tier is None:
        raise ValueError(f"Model not found: {current_model}")

    tier_order = ["flagship", "mid", "small"]
    current_index = tier_order.index(current_tier)

    cheaper_models = []

    for tier in tier_order[current_index + 1:]:
        for model in all_models[tier]:
            cheaper_models.append({
                "provider": provider,
                "model": model,
                "tier": tier
            })

    return cheaper_models



def optimize_workload(
    provider,
    model,
    input_tokens,
    output_tokens,
    cached_input_tokens=0,
    cache_write_tokens=0,
    cache_write_ttl="5m",
    use_batch=False,
    use_meterline=False,
    meterline_eligible=False,
    pricing_period="off_peak"
):
    """
    Calculate original and optimized workload costs.

    Caching and batch processing are mutually exclusive
    in this version to avoid unverified discount stacking.

    Meterline's 20% discount is applied only when eligible.
    """

    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("Token counts cannot be negative")

    if cached_input_tokens < 0 or cache_write_tokens < 0:
        raise ValueError("Cache token counts cannot be negative")

    if cached_input_tokens + cache_write_tokens > input_tokens:
        raise ValueError("Cache tokens cannot exceed total input tokens")

    if use_batch and (cached_input_tokens or cache_write_tokens):
        raise ValueError(
            "Batch processing and caching cannot be combined in this version"
        )

    base_result = calculate_cost(
        provider,
        model,
        input_tokens,
        output_tokens,
        pricing_period=pricing_period
    )

    original_cost = base_result["total_cost"]
    current_cost = original_cost

    cache_savings = 0.0
    batch_savings = 0.0
    meterline_savings = 0.0

    if cached_input_tokens or cache_write_tokens:
        cached_result = calculate_cost_with_caching(
            provider,
            model,
            input_tokens,
            output_tokens,
            cached_input_tokens=cached_input_tokens,
            cache_write_tokens=cache_write_tokens,
            cache_write_ttl=cache_write_ttl,
            pricing_period=pricing_period
        )

        current_cost = cached_result["total_cost"]
        cache_savings = original_cost - current_cost

    if use_batch:
        batch_result = apply_batch_discount(
            current_cost,
            provider
        )

        current_cost = batch_result["final_cost"]
        batch_savings = batch_result["discount_amount"]

    if use_meterline:
        meterline_result = apply_meterline_discount(
            current_cost,
            eligible=meterline_eligible
        )

        current_cost = meterline_result["final_cost"]
        meterline_savings = meterline_result["discount_amount"]

    total_savings = original_cost - current_cost

    return {
        "provider": provider,
        "model": model,
        "original_cost": round(original_cost, 6),
        "optimized_cost": round(current_cost, 6),
        "cache_savings": round(cache_savings, 6),
        "batch_savings": round(batch_savings, 6),
        "meterline_savings": round(meterline_savings, 6),
        "total_savings": round(total_savings, 6)
    }
