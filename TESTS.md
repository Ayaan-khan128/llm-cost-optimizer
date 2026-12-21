# Test Documentation — LLM Cost Optimizer

## 1. Testing Approach

The backend uses Pytest to verify cost calculations, optimization strategies, input validation, and workload processing.

The goal is to ensure that cost calculations remain deterministic and that invalid inputs are rejected before processing.

## 2. Automated Test Coverage

The following 12 tests have been executed successfully.

| No. | Test | Expected Result |
|---|---|---|
| 1 | Calculate OpenAI model cost | Correct cost returned |
| 2 | Reject negative token counts | Validation error |
| 3 | Calculate prompt caching savings | Cached cost calculated correctly |
| 4 | Apply batch discount | Configured discount applied |
| 5 | Apply Meterline discount | 20% discount applied when eligible |
| 6 | Recommend cheaper models | Valid alternatives returned |
| 7 | Combined optimization calculation | Correct optimized cost returned |
| 8 | Reject unsupported model | Validation error |
| 9 | Prevent double-counting savings | Total savings remain consistent |
| 10 | Reject cached tokens exceeding input tokens | Validation error |
| 11 | Validate a correct workload schema | Input accepted |
| 12 | Reject negative tokens in workload schema | Input rejected |

## 3. Manual Integration Testing

The following application workflows were also tested manually:

- Backend health and database connectivity endpoints.
- Saving and retrieving optimization reports.
- Single-workload cost analysis.
- Multiple-workload analysis.
- Model recommendations.
- Prompt caching with supported cache durations.
- Batch processing and Meterline discount calculations.
- Frontend chart and individual workload breakdown.

## 4. Test Execution

Run the following commands from the backend directory:

```bash
pytest -v
```

To run the tests with a short summary:

```bash
pytest -q
```

## 5. Current Test Status

**Automated tests:** 12 passed.

**LLM intake validation:** Not yet implemented or tested. The current test suite validates workload schemas and deterministic cost calculations, but does not cover structured LLM output validation or LLM failure fallback.

## 6. Future Test Improvements

- Add tests for schema validation of structured LLM intake responses.
- Add tests for malformed LLM output and manual fallback.
- Add API tests for invalid and oversized workload requests.
- Add tests for public report privacy.
- Add end-to-end tests for the complete user workflow.