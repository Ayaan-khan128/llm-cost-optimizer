# LLM Cost Optimizer
## Demo Video

Watch the complete project walkthrough:

[LLM Cost Optimizer – Meterline Web Development Assignment](https://youtu.be/PirVzRXG_c0)

This video demonstrates my LLM Cost Optimizer project, developed for the Meterline Web Development Assignment.

The application helps analyze LLM API costs across multiple providers and models and identifies potential savings through model recommendations, prompt caching, batch processing, and Meterline committed-capacity discounts.

**Live Demo:** https://llm-cost-optimizer-alpha-ruddy.vercel.app/

**Backend API:** https://llm-cost-optimizer-k8hs.onrender.com/

**GitHub Repository:** https://github.com/Ayaan-khan128/llm-cost-optimizer

# LLM Cost Optimizer

A web-based tool that helps teams analyze Large Language Model (LLM) usage costs and identify opportunities to reduce spending through model recommendations, prompt caching, batch processing, and Meterline committed-capacity discounts.

## Project Overview

LLM Cost Optimizer is designed to make LLM infrastructure costs easier to understand and optimize. Users can enter one or multiple workloads, compare their original and optimized costs, and review a detailed breakdown of potential savings.

The application uses a deterministic cost calculation engine to provide transparent and reproducible cost estimates.

## Application Screenshots

### 1. Main Dashboard
![Meterline Dashboard](screenshots/llm%201.png)

### 2. Cost Analysis
![Cost Analysis](screenshots/llm%202.png)

### 3. Optimization Results
![Optimization Results](screenshots/llm%203.png)

### 4. Model Recommendations
![Model Recommendations](screenshots/llm%204.png)

## Key Features

- Multi-workload cost analysis.
- Support for multiple LLM providers.
- Prompt caching and cache-write cost calculations.
- Batch processing discounts.
- Meterline committed-capacity discount simulation.
- Alternative model recommendations.
- Cost breakdown and savings visualization.
- Automated backend tests.

## Technology Stack

**Frontend:** React, TypeScript, Vite, CSS, Recharts

**Backend:** Python, FastAPI, Pydantic

**Database:** PostgreSQL, SQLAlchemy

**Testing:** Pytest

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or later
- Node.js and npm
- Git
- PostgreSQL database

### 1. Clone the Repository

```bash
git clone https://github.com/Ayaan-khan128/llm-cost-optimizer.git
cd llm-cost-optimizer
```

### 2. Backend Setup

Open a terminal in the project root:

```bash
cd backend
python -m venv venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy psycopg[binary] pydantic-settings python-dotenv pytest
```

Create a `.env` file inside the `backend` directory:

```env
DATABASE_URL=your_postgresql_connection_string
```

Start the backend:

```bash
uvicorn main:app --reload
```

Backend API: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:5173`

### 4. Run Automated Tests

From the backend directory, activate your virtual environment and run:

```bash
pytest -v
```

**Important:** Never commit your `.env` file or expose database credentials or API keys in the repository.

## API Endpoints

The backend exposes the following REST API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/api/health` | Backend health check |
| GET | `/api/db-health` | Database connectivity check |
| POST | `/api/reports` | Save an optimization report |
| GET | `/api/reports/{report_id}` | Retrieve a saved report |
| POST | `/api/workloads/validate` | Validate workload input |
| POST | `/api/workloads/analyze` | Analyze a single workload |
| POST | `/api/workloads/analyze-batch` | Analyze multiple workloads |
| POST | `/api/workloads/recommendations` | Get alternative model recommendations |

Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

## Optimization Strategies

### 1. Model Optimization
Compare available models and identify lower-cost alternatives.

### 2. Prompt Caching
Calculate savings from cached input tokens and account for cache-write costs and TTL pricing.

### 3. Batch Processing
Apply supported provider-specific batch discounts.

### 4. Meterline Committed Capacity
Simulate a 20% discount for eligible workloads.

All optimization strategies are calculated through the backend cost engine.

## Testing

The project includes automated tests covering:

- Token-based cost calculations.
- Input validation.
- Prompt caching.
- Batch discounts.
- Meterline discounts.
- Model recommendations.
- Combined optimization.
- Savings calculation and double-counting prevention.

Run `pytest -v` from the backend directory to execute the test suite.

## Project Status

**Status: Deployed and operational**

- Frontend deployed on Vercel.
- Backend deployed on Render.
- PostgreSQL database connected successfully.
- Workload analysis tested on the live application.
- Report saving and retrieval APIs tested successfully.
- GitHub Actions CI pipeline configured.
- Demo video available on YouTube.

**Note:** AI-powered natural-language intake, transactional email, and public shareable report pages remain future enhancements.



## License

This project is developed as part of the Credex Web Development Intern assignment.