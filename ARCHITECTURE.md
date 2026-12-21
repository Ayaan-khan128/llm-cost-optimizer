# System Architecture

## 1. Overview

LLM Cost Optimizer follows a client-server architecture.

The React and TypeScript frontend provides the user interface, while the FastAPI backend handles workload validation, cost calculations, optimization strategies, recommendations, and report management.

PostgreSQL is used to persist saved optimization reports.

## 2. Technology Stack

| Layer | Technology | Responsibility |
|---|---|---|
| Frontend | React, TypeScript, Vite | User interface and interactions |
| Styling | CSS | Dashboard presentation |
| Charts | Recharts | Cost and savings visualization |
| Backend | Python, FastAPI | REST API and business logic |
| Validation | Pydantic | Request validation |
| Cost Engine | Python | Deterministic cost calculations |
| Database | PostgreSQL | Persistent report storage |
| ORM | SQLAlchemy | Database operations |
| Testing | Pytest | Automated backend tests |

## 3. High-Level Architecture

```text
                  USER
                   |
                   v
        REACT + TYPESCRIPT FRONTEND
                   |
             HTTP / REST API
                   |
                   v
             FASTAPI BACKEND
                   |
          +--------+---------+
          |                  |
          v                  v
    INPUT VALIDATION    COST ENGINE
       (Pydantic)       (Python)
                            |
                 +----------+----------+
                 |          |          |
                 v          v          v
              Caching     Batch    Meterline
              Pricing   Discounts  Discount
                 |
                 v
          OPTIMIZATION RESULTS
                 |
          +------+------+
          |             |
          v             v
      FRONTEND       POSTGRESQL
      RESULTS        DATABASE
                     (Reports)
```

## 4. Frontend Responsibilities

The frontend is responsible for:

- Collecting workload information.
- Managing optimization settings.
- Sending requests to backend APIs.
- Displaying cost calculations and savings.
- Showing alternative model recommendations.
- Visualizing original and optimized costs.

The frontend does not independently calculate authoritative optimization costs. It displays results returned by the backend.

## 5. Backend Responsibilities

The FastAPI backend handles the application's core business logic and data operations.

Its responsibilities include:

- **API handling:** Exposes REST endpoints for workload validation, cost analysis, recommendations, and saved reports.
- **Input validation:** Uses Pydantic schemas to validate provider names, model names, token counts, and workload limits.
- **Cost calculation:** Uses the Python cost engine to calculate original costs and apply supported optimization strategies.
- **Optimization:** Handles prompt caching, batch discounts, cheaper model recommendations, and the Meterline committed-capacity discount.
- **Database operations:** Uses SQLAlchemy to save and retrieve optimization reports from PostgreSQL.
- **Error handling:** Returns appropriate API errors for invalid inputs and unsupported configurations.

The backend is the authoritative source for cost calculations. The frontend sends workload data to the backend and displays the returned results.

## 6. Cost Engine and Optimization Logic

The cost engine is implemented in Python and provides deterministic calculations based on the pricing data configured in the backend.

### Cost Calculation

For each workload, the engine considers:

- LLM provider and model.
- Input token count.
- Output token count.
- Applicable pricing rules, including supported long-context rates.

The original cost is calculated before optimization strategies are applied.

### Optimization Strategies

The engine supports the following strategies:

1. **Prompt Caching:** Calculates eligible cached-input and cache-write costs using configured rates and cache duration.
2. **Batch Processing:** Applies the configured provider-specific batch discount.
3. **Cheaper Model Recommendations:** Identifies lower-cost model alternatives within the supported provider catalog.
4. **Meterline Committed Capacity:** Applies a 20% discount when the workload is eligible.

### Savings Calculation

The engine calculates the savings from each applicable strategy and returns:

- Original cost.
- Optimized cost.
- Prompt caching savings.
- Batch processing savings.
- Meterline savings.
- Total savings.

Batch processing and prompt caching are currently treated as mutually exclusive to prevent unsupported combinations. Discounts are applied sequentially, and savings are calculated against the appropriate intermediate cost to avoid double-counting.

All calculations are performed by the backend rather than the frontend.

## 7. Database and Data Persistence

The application uses PostgreSQL to persist saved optimization reports. SQLAlchemy is used as the Object-Relational Mapping (ORM) layer.

### Saved Reports Table

The `saved_reports` table stores the following information:

| Field | Description |
|---|---|
| `id` | Internal primary key |
| `report_id` | Unique public report identifier |
| `company_name` | Optional company name |
| `email` | Optional email address |
| `current_monthly_cost` | Original estimated monthly cost |
| `optimized_monthly_cost` | Estimated cost after optimization |
| `monthly_savings` | Estimated monthly savings |
| `report_data` | Serialized report details |
| `created_at` | Report creation timestamp |

### Data Access Flow

1. The frontend sends report information to the backend.
2. FastAPI validates the incoming data.
3. SQLAlchemy creates a database record.
4. PostgreSQL stores the report.
5. The backend retrieves saved reports using their unique report identifiers.
6. Public report responses exclude private contact fields such as email and company name.

Database credentials are stored in environment variables and are not included in the source code.

## 8. API Communication and Data Flow

The frontend communicates with the backend through HTTP REST APIs using JSON request and response bodies.

### Workload Analysis Flow

1. The user enters one or more LLM workloads in the React dashboard.
2. The user selects optimization settings, such as batch processing, prompt caching, and Meterline eligibility.
3. The frontend sends the workload data to the FastAPI analysis endpoint.
4. Pydantic validates the request.
5. The cost engine calculates the original and optimized costs.
6. The backend returns a structured JSON response containing cost breakdowns and savings.
7. The frontend updates the dashboard with summary cards, charts, recommendations, and individual workload results.

### Saved Report Flow

1. The frontend submits report information to the report creation endpoint.
2. The backend validates and stores the report in PostgreSQL.
3. The backend returns a unique report identifier.
4. The frontend can use that identifier to retrieve the saved report through the public report endpoint.

### Main API Endpoints

| Endpoint | Purpose |
|---|---|
| `GET /api/health` | Checks backend health |
| `GET /api/db-health` | Checks database connectivity |
| `POST /api/workloads/validate` | Validates workload input |
| `POST /api/workloads/analyze` | Analyzes an individual workload |
| `POST /api/workloads/analyze-batch` | Analyzes multiple workloads |
| `POST /api/workloads/recommendations` | Returns cheaper model alternatives |
| `POST /api/reports` | Creates a saved report |
| `GET /api/reports/{report_id}` | Retrieves a saved report |

## 9. Security and Design Decisions

### Security Measures

- Database credentials are loaded from environment variables.
- Environment files containing secrets are excluded through `.gitignore`.
- Pydantic validates incoming workload data before processing.
- Token counts must be non-negative.
- Workload batches have a maximum size of 50.
- Public report responses exclude email and company name fields.
- CORS is configured to allow requests from the local frontend during development.

### Design Decisions

**Backend-based cost calculations:** All authoritative cost calculations happen on the backend to maintain consistency and prevent frontend manipulation.

**Deterministic optimization:** The cost engine uses configured pricing data and mathematical rules rather than relying on an LLM to calculate costs.

**Pydantic validation:** Structured request validation helps reject invalid inputs before they reach the cost engine.

**PostgreSQL persistence:** PostgreSQL provides persistent storage for saved optimization reports.

**React and TypeScript:** The frontend uses component-based development and TypeScript interfaces to improve code organization and maintainability.

### Current Implementation Scope

The current implementation focuses on deterministic cost analysis, workload validation, optimization strategies, model recommendations, dashboard visualizations, and PostgreSQL report persistence.

Features such as AI-powered natural-language intake, transactional email delivery, automated lead capture, public social preview metadata, and production deployment should only be considered complete once they have been implemented and tested.