from pydantic import ValidationError
from schemas import WorkloadInput

import pytest

from cost_engine import (
    calculate_cost,
    calculate_cost_with_caching,
    apply_batch_discount,
    apply_meterline_discount,
    get_cheaper_models,
    optimize_workload,
)


def test_calculate_cost_openai():
    result = calculate_cost(
        provider="openai",
        model="gpt-6.2-sol",
        input_tokens=100000,
        output_tokens=20000
    )

    assert result["input_cost"] == 0.20
    assert result["output_cost"] == 0.20
    assert result["total_cost"] == 0.40


def test_calculate_cost_rejects_negative_tokens():
    with pytest.raises(ValueError):
        calculate_cost(
            provider="openai",
            model="gpt-6.2-sol",
            input_tokens=-100,
            output_tokens=20000
        )


def test_prompt_caching_reduces_cost():
    result = calculate_cost_with_caching(
        provider="openai",
        model="gpt-6.2-sol",
        input_tokens=100000,
        output_tokens=20000,
        cached_input_tokens=40000
    )

    assert result["total_cost"] == 0.324
    assert result["total_cost"] < 0.40


def test_batch_discount():
    result = apply_batch_discount(
        total_cost=0.40,
        provider="openai"
    )

    assert result["final_cost"] == 0.20


def test_meterline_discount():
    result = apply_meterline_discount(
        total_cost=0.40,
        eligible=True
    )

    assert result["final_cost"] == 0.32


def test_cheaper_model_recommendations():
    result = get_cheaper_models(
        provider="openai",
        current_model="gpt-6.3-astra"
    )

    assert len(result) == 2
    assert result[0]["model"] == "gpt-6.2-sol"
    assert result[1]["model"] == "gpt-6-luna"


def test_combined_optimization():
    result = optimize_workload(
        provider="openai",
        model="gpt-6.2-sol",
        input_tokens=100000,
        output_tokens=20000,
        cached_input_tokens=40000,
        use_meterline=True,
        meterline_eligible=True
    )

    assert result["original_cost"] == 0.40
    assert result["optimized_cost"] == 0.2592
    assert result["total_savings"] == 0.1408


def test_invalid_model_rejected():
    with pytest.raises(ValueError):
        calculate_cost(
            provider="openai",
            model="invalid-model",
            input_tokens=100000,
            output_tokens=20000
        )


def test_no_double_counting_of_savings():
    result = optimize_workload(
        provider="openai",
        model="gpt-6.2-sol",
        input_tokens=100000,
        output_tokens=20000,
        cached_input_tokens=40000,
        use_meterline=True,
        meterline_eligible=True
    )

    calculated_savings = (
        result["cache_savings"]
        + result["batch_savings"]
        + result["meterline_savings"]
    )

    assert result["total_savings"] == pytest.approx(calculated_savings)
    assert result["original_cost"] - result["optimized_cost"] == pytest.approx(
        result["total_savings"]
    )


def test_cached_tokens_cannot_exceed_input_tokens():
    with pytest.raises(ValueError):
        calculate_cost_with_caching(
            provider="openai",
            model="gpt-6.2-sol",
            input_tokens=10000,
            output_tokens=2000,
            cached_input_tokens=15000
        )


def test_workload_schema_accepts_valid_input():
    workload = WorkloadInput(
        provider="OPENAI",
        model="gpt-6.2-sol",
        input_tokens=2_000_000,
        output_tokens=500_000
    )

    assert workload.provider == "openai"
    assert workload.input_tokens == 2_000_000
    assert workload.output_tokens == 500_000


def test_workload_schema_rejects_negative_tokens():
    with pytest.raises(ValidationError):
        WorkloadInput(
            provider="openai",
            model="gpt-6.2-sol",
            input_tokens=-100,
            output_tokens=500_000
        )
