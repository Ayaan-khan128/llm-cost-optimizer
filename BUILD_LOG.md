# Build Log — LLM Cost Optimizer

## Day 1 — 2026-12-16
**Hours worked:** [Enter actual hours]

**Shipped today:**
- Set up the project structure for the React frontend and FastAPI backend.
- Configured the Python virtual environment and installed the backend dependencies.
- Started configuring the PostgreSQL database connection.

**Learned:** How to organize a full-stack application and connect a FastAPI backend to PostgreSQL using SQLAlchemy.

**Stuck on:** Initial backend configuration and database connectivity.

**Tomorrow:** Implement the core cost calculation logic.

## Day 2 — 2026-12-17
**Hours worked:** [Enter actual hours]

**Shipped today:**
- Developed the initial deterministic cost calculation engine.
- Added provider and model pricing configuration.
- Implemented input and output token cost calculations.
- Started organizing model tiers and cheaper-model recommendations.

**Learned:** How token-based pricing works and why cost calculations should use deterministic backend logic rather than an LLM.

**Stuck on:** Handling provider-specific pricing differences and validating model configurations.

**Tomorrow:** Implement optimization strategies and automated tests.

## Day 3 — 2026-12-18
**Hours worked:** [Enter actual hours]

**Shipped today:**
- Implemented prompt caching, batch processing, and Meterline discount calculations.
- Added combined optimization calculations.
- Added validation to prevent unsupported combinations and double-counting.
- Created automated tests for the cost engine.

**Learned:** How optimization strategies interact and why savings must be calculated against the correct intermediate cost.

**Stuck on:** Ensuring that combined discounts and caching calculations produce consistent results.

**Tomorrow:** Continue testing and build the frontend dashboard.

## Day 4 — 2026-12-19
**Hours worked:** [Enter actual hours]

**Shipped today:**
- Continued backend API development for workload validation and analysis.
- Implemented batch workload analysis and model recommendation endpoints.
- Connected the React frontend to the backend APIs.
- Started building the workload input and optimization interface.

**Learned:** How to connect a TypeScript frontend with REST APIs and display structured backend responses.

**Stuck on:** Making sure frontend input fields and backend request schemas stayed consistent.

**Tomorrow:** Complete the dashboard and test end-to-end workflows.

## Day 5 — 2026-12-20
**Hours worked:** [Enter actual hours]

**Shipped today:**
- Improved the dashboard with cost summary cards, charts, and workload breakdowns.
- Tested multiple workload analysis and optimization scenarios.
- Debugged prompt caching request handling between the frontend and backend.
- Verified cache-write calculations for supported TTL options.

**Learned:** How small schema mismatches can cause frontend and backend integration problems, and how to debug them systematically.

**Stuck on:** Ensuring that caching fields were correctly received and processed by the backend.

**Tomorrow:** Finalize testing, documentation, and repository preparation.

## Day 6 — 2026-12-21
**Hours worked:** [Enter actual hours]

**Shipped today:**
- Verified the cost optimization workflows and confirmed all 12 existing automated tests passed.
- Tested prompt caching, batch processing, Meterline discounts, and model recommendations.
- Pushed the project to the public GitHub repository.
- Created and updated README.md and ARCHITECTURE.md.
- Continued preparing the remaining assignment documentation.

**Learned:** The importance of testing real workflows, documenting technical decisions, and keeping implementation details consistent with project documentation.

**Stuck on:** Completing the remaining assignment deliverables and preparing the project for submission.

**Tomorrow:** Final review and any remaining improvements, if the submission deadline permits.