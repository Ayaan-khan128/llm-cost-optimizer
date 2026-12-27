from database import test_connection,Base, engine,get_db
import models
from fastapi import FastAPI,Depends,HTTPException
from fastapi.middleware.cors import CORSMiddleware
import json
from uuid import uuid4
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from schemas import WorkloadInput,WorkloadBatch
from cost_engine import optimize_workload
from cost_engine import get_cheaper_models

app = FastAPI(
    title="LLM Cost Optimizer API",
    description="Analyze and optimize LLM API costs.",
    version="1.0.0"
)

class CreateReportRequest(BaseModel):
    company_name: str | None = None
    email: str | None = None

    current_monthly_cost: float = Field(ge=0)
    optimized_monthly_cost: float = Field(ge=0)

    report_data: dict

@app.on_event("startup")
def create_database_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "https://llm-cost-optimizer-alpha-ruddy.vercel.app"
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "LLM Cost Optimizer API is running!"
    }

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "LLM Cost Optimizer Backend"
    }


@app.post("/api/workloads/validate")
def validate_workload(workload: WorkloadInput):
    return {
        "message": "Workload validated successfully!",
        "workload": workload.model_dump()
    }


@app.post("/api/workloads/analyze")
def analyze_workload(workload: WorkloadInput):
    try:
        result = optimize_workload(
            provider=workload.provider,
            model=workload.model,
            input_tokens=workload.input_tokens,
            output_tokens=workload.output_tokens,
            use_meterline=True,
            meterline_eligible=True
        )

        return {
            "message": "Workload analyzed successfully!",
            "analysis": result
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/workloads/analyze-batch")
def analyze_workload_batch(batch: WorkloadBatch):
    print("RECEIVED BATCH DATA:", batch.model_dump())
    results = []

    try:
        for workload in batch.workloads:
            result = optimize_workload(
               provider=workload.provider,
               model=workload.model,
               input_tokens=workload.input_tokens,
               output_tokens=workload.output_tokens,
               cached_input_tokens=batch.cached_input_tokens,
               cache_write_tokens=batch.cache_write_tokens,
               cache_write_ttl=batch.cache_write_ttl,
               use_batch=batch.use_batch,
               use_meterline=batch.use_meterline,
               meterline_eligible=batch.meterline_eligible
            )

            results.append(result)

        total_original_cost = sum(
            item["original_cost"] for item in results
        )

        total_optimized_cost = sum(
            item["optimized_cost"] for item in results
        )

        total_savings = sum(
            item["total_savings"] for item in results
        )

        return {
            "message": "Multiple workloads analyzed successfully!",
            "workload_count": len(results),
            "results": results,
            "summary": {
                "original_cost": round(total_original_cost, 6),
                "optimized_cost": round(total_optimized_cost, 6),
                "total_savings": round(total_savings, 6)
            }
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/workloads/recommendations")
def workload_recommendations(workload: WorkloadInput):
    try:
        recommendations = get_cheaper_models(
            provider=workload.provider,
            current_model=workload.model
        )

        return {
            "message": "Recommendations generated successfully!",
            "provider": workload.provider,
            "current_model": workload.model,
            "recommendations": recommendations
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/db-health")
def database_health():
    try:
        result = test_connection()
        return {
            "status": "connected",
            "database": "PostgreSQL",
            "test_result": result
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.post("/api/reports")
def save_report(
    report: CreateReportRequest,
    db: Session = Depends(get_db)
):
    try:
        monthly_savings = (
            report.current_monthly_cost
            - report.optimized_monthly_cost
        )

        new_report = models.SavedReport(
            report_id=str(uuid4()),
            company_name=report.company_name,
            email=report.email,
            current_monthly_cost=report.current_monthly_cost,
            optimized_monthly_cost=report.optimized_monthly_cost,
            monthly_savings=monthly_savings,
            report_data=json.dumps(report.report_data)
        )

        db.add(new_report)
        db.commit()
        db.refresh(new_report)

        return {
            "message": "Report saved successfully!",
            "report_id": new_report.report_id,
            "current_monthly_cost": new_report.current_monthly_cost,
            "optimized_monthly_cost": new_report.optimized_monthly_cost,
            "monthly_savings": new_report.monthly_savings
        }

    except Exception as e:
        db.rollback()
        return {
            "status": "error",
            "message": str(e)
        }    

@app.get("/api/reports/{report_id}")
def get_report(
    report_id: str,
    db: Session = Depends(get_db)
):
    report = (
        db.query(models.SavedReport)
        .filter(models.SavedReport.report_id == report_id)
        .first()
    )

    if not report:
        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    return {
        "report_id": report.report_id,
        "current_monthly_cost": report.current_monthly_cost,
        "optimized_monthly_cost": report.optimized_monthly_cost,
        "monthly_savings": report.monthly_savings,
        "report_data": json.loads(report.report_data),
        "created_at": report.created_at
    }    