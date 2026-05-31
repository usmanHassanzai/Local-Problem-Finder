from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, Float, Text
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

Base = declarative_base()


class Opportunity(Base):
    __tablename__ = "opportunities"

    id = Column(Integer, primary_key=True)
    source_id = Column(String, unique=True, index=True)
    title = Column(String)
    content = Column(Text)
    url = Column(String)
    source = Column(String)
    city = Column(String, index=True)

    # AI Classification
    is_problem = Column(Boolean)
    category = Column(String, index=True)
    problem_summary = Column(String)
    ai_solution_suggestion = Column(Text)

    # Advanced Scoring
    severity_score = Column(Integer, default=0)
    solvability_score = Column(Integer, default=0)
    frequency_score = Column(Integer, default=1)

    # Trend tracking
    first_seen = Column(DateTime, default=datetime.utcnow)
    last_seen = Column(DateTime, default=datetime.utcnow)
    times_seen = Column(Integer, default=1)
    trend = Column(String, default="new")  # "new", "growing", "stable", "declining"

    created_at = Column(DateTime, default=datetime.utcnow)


engine = create_engine(
    "sqlite:///problem_database.db",
    connect_args={"check_same_thread": False},
)
Base.metadata.create_all(bind=engine)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def find_similar_opportunity(session, summary: str, category: str, city: str):
    """
    Find an existing opportunity with the same category and city
    whose problem summary is very similar (basic deduplication).
    """
    if not summary:
        return None

    # Look for opportunities with same category+city, then check text overlap
    candidates = (
        session.query(Opportunity)
        .filter(Opportunity.category == category, Opportunity.city == city)
        .all()
    )

    keywords = set(summary.lower().split())
    for candidate in candidates:
        if not candidate.problem_summary:
            continue
        existing_keywords = set(candidate.problem_summary.lower().split())
        # If >50% keyword overlap, consider it a duplicate
        overlap = keywords & existing_keywords
        if len(overlap) > max(len(keywords), len(existing_keywords)) * 0.5:
            return candidate

    return None


def save_opportunity(session, data: dict):
    """Save an opportunity with deduplication and trend tracking."""
    # 1. Check exact duplicate by source_id
    existing = (
        session.query(Opportunity)
        .filter(Opportunity.source_id == data["source_id"])
        .first()
    )
    if existing:
        # Update last_seen and times_seen
        existing.last_seen = datetime.utcnow()
        existing.times_seen = (existing.times_seen or 1) + 1
        _update_trend(existing)
        session.commit()
        return existing

    # 2. Check for similar problem (deduplication)
    similar = find_similar_opportunity(
        session,
        data.get("problem_summary", ""),
        data.get("category", ""),
        data.get("city", ""),
    )

    if similar:
        # Merge: bump frequency, update trend, keep the better scoring one
        similar.frequency_score = (similar.frequency_score or 1) + 1
        similar.last_seen = datetime.utcnow()
        similar.times_seen = (similar.times_seen or 1) + 1

        # Keep the higher severity/solvability
        new_sev = data.get("severity_score", 0)
        new_sol = data.get("solvability_score", 0)
        if new_sev > (similar.severity_score or 0):
            similar.severity_score = new_sev
        if new_sol > (similar.solvability_score or 0):
            similar.solvability_score = new_sol

        _update_trend(similar)
        session.commit()
        return similar

    # 3. Brand new opportunity
    now = datetime.utcnow()
    opp = Opportunity(
        **data,
        first_seen=now,
        last_seen=now,
        times_seen=1,
        trend="new",
    )
    session.add(opp)
    session.commit()
    session.refresh(opp)
    return opp


def _update_trend(opp):
    """Calculate if a problem is growing, stable, or declining."""
    if opp.times_seen and opp.times_seen >= 5:
        opp.trend = "growing"
    elif opp.times_seen and opp.times_seen >= 3:
        opp.trend = "stable"
    elif opp.times_seen and opp.times_seen >= 2:
        opp.trend = "emerging"
    else:
        opp.trend = "new"
