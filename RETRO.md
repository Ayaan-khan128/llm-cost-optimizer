## 2. A decision I reversed during the week, and what changed my mind

One important decision I made during development was how to handle prompt caching and batch processing in the optimization engine. Initially, I wanted to expose both as optimization options so users could benefit from multiple cost-saving strategies. However, while implementing and testing the calculations, I recognized that combining these two mechanisms without carefully accounting for their pricing rules could produce misleading savings.

Prompt caching changes the cost of eligible input tokens, while batch processing applies a separate discount to eligible requests. Simply adding their individual savings could incorrectly count the same portion of the workload more than once. I decided to make the two options mutually exclusive in the current implementation rather than risk presenting inaccurate results.

I updated the backend optimization logic and added frontend validation to prevent users from selecting both options together. I also tested the behavior and included a test for preventing double-counting of savings.

This decision taught me that a cost optimization tool should prioritize trustworthy calculations over offering the maximum number of selectable options. A simpler result that can be explained and defended is more valuable than an impressive-looking savings figure that may not reflect actual provider billing.

## 1. The hardest bug I hit, and how I found it

The hardest bug I encountered was getting prompt caching to work correctly between the React frontend and FastAPI backend. The frontend appeared to send the correct caching information, including cached input tokens, cache-write tokens, and cache-write TTL. However, the backend optimization results did not reflect the caching values entered by the user.

Initially, I suspected that the problem was in the frontend request or the cost calculation function. I checked the request payload and reviewed the API endpoint responsible for analyzing workloads. The calculation logic itself was not the main issue.

After investigating further, I checked the Pydantic `WorkloadBatch` schema in `backend/schemas.py`. I discovered that the saved schema definition did not contain the caching fields, even though I had expected them to be available. As a result, the backend was not receiving those values as part of the validated workload data.

I corrected the schema by adding `cached_input_tokens`, `cache_write_tokens`, and `cache_write_ttl` with appropriate defaults and validation. I then restarted the backend and verified that all expected fields were present. After removing temporary debugging statements, I tested the feature again through the frontend.

The caching calculations then worked correctly, including both five-minute and one-hour cache-write options. One interesting result was that an initial cache write could temporarily increase cost because writing cached data can be more expensive than ordinary input processing.

This experience taught me to debug the complete data flow instead of assuming that a working frontend request means the backend has received and processed every field correctly.

## 3. How my intake prompt evolved

The original idea for the intake feature was to let users describe their LLM workloads in ordinary language instead of manually estimating every token count and configuration. For example, a user might describe a customer-support chatbot, its approximate monthly request volume, the model being used, and the fact that it has a long repeated system prompt.

During planning, I realized that simply asking an LLM to summarize this description would not be sufficient. The output needed to be structured so that the backend could validate it and pass reliable values to the deterministic cost engine.

I therefore designed a system prompt that instructs the model to extract workload information, return JSON matching a predefined schema, avoid inventing missing token counts or model details, and identify fields that require user input. I also planned validation rules for supported providers, model names, token counts, and missing information. If the AI response is invalid or unavailable, the intended fallback is manual workload entry.

One example of an ambiguous input is: "We run a support bot with a long system prompt and receive thousands of conversations every month." This description does not provide exact token counts, a precise model, or a confirmed request volume. The planned prompt should leave unknown values missing instead of guessing.

The natural-language intake feature was not implemented or tested in the submitted version. Therefore, I cannot honestly claim that this example broke an early prompt or that I measured improvements across prompt iterations.

This planning process helped me understand that structured output and validation are essential when AI-generated information is used by another system.

## 4. How I used AI coding tools

I primarily used ChatGPT as an AI coding assistant throughout this project. I used it to understand unfamiliar concepts, plan the backend and frontend structure, generate initial code suggestions, debug errors, improve API integration, and prepare project documentation. I also used it to understand cost calculations involving model pricing, prompt caching, batch discounts, and Meterline committed-capacity discounts.

I did not treat generated code as automatically correct. I created and edited the project files, ran the backend and frontend locally, tested API endpoints through Swagger, checked database connectivity, and executed the automated test suite. I used the results from these checks to decide whether a change actually worked.

One important example occurred while implementing prompt caching. The frontend was sending the caching fields, but the backend was not applying them correctly. An initial debugging direction focused on the request and calculation flow. I inspected the actual Pydantic schema in `backend/schemas.py` and discovered that the saved `WorkloadBatch` model did not contain the caching fields. I corrected the schema, restarted the backend, verified that the fields were recognized, and tested the caching scenarios again.

This experience reminded me that AI-generated explanations are hypotheses, not proof. I also avoided relying on AI alone for final verification of pricing, validation, and cost calculations. These require checking source information and testing the actual implementation.

Overall, I used AI to accelerate learning and development, but relied on code inspection, manual verification, and automated tests to validate the results.

## 5. Self-rating and reflection

I would rate myself as follows:

- **Discipline — 8/10:** I consistently worked through the project step by step, tested changes, fixed issues, and maintained project documentation.
- **Code quality — 7/10:** I implemented a modular backend, separated cost calculations from API routes, used Pydantic validation, and wrote automated tests. However, I recognize that the code needs further review and production hardening.
- **Design sense — 7/10:** I focused on creating a clean dashboard with clear workload inputs, optimization controls, cost summaries, recommendations, and charts.
- **Problem-solving — 8/10:** I investigated issues systematically, including database connectivity, API validation, caching calculations, and frontend-backend integration, rather than simply ignoring errors.
- **Product thinking — 6/10:** I considered the user journey and business value behind cost optimization, including savings visibility and lead capture. However, I have not yet validated the product with real customer conversations or completed all planned features.

My biggest learning is that building a working application is only one part of product development. Reliability, accurate data, user validation, security, and honest communication about limitations are equally important.

I would like to improve my ability to design production-ready systems, validate ideas with users, and make better engineering decisions independently.