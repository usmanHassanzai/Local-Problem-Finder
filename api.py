from fastapi import FastAPI, Query, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from database import Opportunity, Base
from typing import Optional
import os

app = FastAPI(title="Local Problem Finder API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = os.path.join(os.path.dirname(__file__), "problem_database.db")
engine = create_engine(
    f"sqlite:///{DB_PATH}", connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/api/opportunities")
def get_opportunities(
    city: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    trend: Optional[str] = Query(None),
    db=Depends(get_db),
):
    query = db.query(Opportunity)
    if city:
        query = query.filter(Opportunity.city == city)
    if category:
        query = query.filter(Opportunity.category == category)
    if trend:
        query = query.filter(Opportunity.trend == trend)

    opps = query.all()
    result = []
    for opp in opps:
        total_score = (
            (opp.severity_score or 0)
            + (opp.solvability_score or 0)
            + (opp.frequency_score or 0)
        )
        result.append(
            {
                "id": opp.id,
                "title": opp.title,
                "url": opp.url,
                "source": opp.source,
                "city": opp.city,
                "category": opp.category,
                "problem_summary": opp.problem_summary,
                "ai_solution_suggestion": opp.ai_solution_suggestion,
                "severity_score": opp.severity_score or 0,
                "solvability_score": opp.solvability_score or 0,
                "frequency_score": opp.frequency_score or 1,
                "total_score": total_score,
                "trend": opp.trend or "new",
                "times_seen": opp.times_seen or 1,
                "first_seen": str(opp.first_seen) if opp.first_seen else None,
                "created_at": str(opp.created_at),
            }
        )
    result.sort(key=lambda x: x["total_score"], reverse=True)
    return result


@app.get("/api/filters")
def get_filters(db=Depends(get_db)):
    cities = [r[0] for r in db.query(Opportunity.city).distinct().all() if r[0]]
    categories = [
        r[0] for r in db.query(Opportunity.category).distinct().all() if r[0]
    ]
    sources = [r[0] for r in db.query(Opportunity.source).distinct().all() if r[0]]
    trends = [r[0] for r in db.query(Opportunity.trend).distinct().all() if r[0]]
    return {
        "cities": cities,
        "categories": categories,
        "sources": sources,
        "trends": trends,
    }


@app.get("/api/stats")
def get_stats(db=Depends(get_db)):
    total = db.query(Opportunity).count()
    cities = db.query(Opportunity.city).distinct().count()
    categories = db.query(Opportunity.category).distinct().count()
    sources = db.query(Opportunity.source).distinct().count()
    growing = (
        db.query(Opportunity).filter(Opportunity.trend == "growing").count()
    )
    avg_severity = db.query(func.avg(Opportunity.severity_score)).scalar() or 0
    return {
        "total_opportunities": total,
        "cities_monitored": cities,
        "categories_tracked": categories,
        "sources_active": sources,
        "growing_problems": growing,
        "avg_severity": round(float(avg_severity), 1),
    }

frontend_dist = os.path.join(os.path.dirname(__file__), "frontend", "dist")
if os.path.exists(frontend_dist):
    app.mount("/", StaticFiles(directory=frontend_dist, html=True), name="static")

@app.exception_handler(404)
async def custom_404_handler(request, __):
    if os.path.exists(frontend_dist):
        return FileResponse(os.path.join(frontend_dist, "index.html"))
    return {"detail": "Not Found"}
