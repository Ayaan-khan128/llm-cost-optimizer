
from pydantic import BaseModel, Field, field_validator


SUPPORTED_PROVIDERS = [
    "openai",
    "anthropic",
    "google",
    "mistral",
    "deepseek",
    "together"
]


class WorkloadInput(BaseModel):
    provider: str
    model: str
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)

    @field_validator("provider")
    @classmethod
    def validate_provider(cls, value):
        value = value.lower().strip()

        if value not in SUPPORTED_PROVIDERS:
            raise ValueError("Unsupported LLM provider")

        return value

    @field_validator("model")
    @classmethod
    def validate_model(cls, value):
        if not value.strip():
            raise ValueError("Model name cannot be empty")

        return value.strip()


class WorkloadBatch(BaseModel):
    workloads: list[WorkloadInput] = Field(min_length=1, max_length=50)

    use_batch: bool = False
    use_meterline: bool = True
    meterline_eligible: bool = True

    cached_input_tokens: int = Field(default=0, ge=0)
    cache_write_tokens: int = Field(default=0, ge=0)
    cache_write_ttl: str = "5m"