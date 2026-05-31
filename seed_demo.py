"""
seed_demo.py — Populate the database with demo opportunities for UI testing.
Run with: python seed_demo.py
"""
from database import SessionLocal, Opportunity, Base, engine
from datetime import datetime

Base.metadata.create_all(bind=engine)

demo_data = [
    {
        "source_id": "demo_001",
        "title": "Karachi hospitals constantly running out of basic medicines — patients suffering",
        "content": "Went to three different government hospitals today. None had paracetamol in stock. This is a recurring crisis.",
        "url": "https://reddit.com/r/karachi/demo1",
        "source": "r/karachi",
        "city": "Karachi",
        "is_problem": True,
        "category": "hospital",
        "problem_summary": "Persistent medicine stockouts at government hospitals are forcing patients to buy expensive alternatives from private pharmacies.",
        "ai_solution_suggestion": "💡 MedTrack PK | A B2B medicine inventory SaaS that alerts hospital procurement officers when stock drops below critical thresholds, with automated vendor ordering. | Target: Hospital administrators and pharmacy managers | Revenue: Subscription SaaS — PKR 15,000/month per hospital",
        "severity_score": 9,
        "solvability_score": 8,
        "frequency_score": 5,
        "trend": "growing",
        "times_seen": 7,
    },
    {
        "source_id": "demo_002",
        "title": "Home AC repair technicians in Karachi are unreliable and overpriced — no accountability",
        "content": "Booked 3 different technicians from random WhatsApp contacts. Two didn't show up. One charged 3x the market rate.",
        "url": "https://reddit.com/r/karachi/demo2",
        "source": "r/karachi",
        "city": "Karachi",
        "is_problem": True,
        "category": "Home service",
        "problem_summary": "No reliable, verified platform for booking trustworthy home appliance repair technicians in Karachi.",
        "ai_solution_suggestion": "💡 FixKaro | A hyperlocal, rated & verified handyman booking app for Karachi — like Urban Company but Pakistan-first with WhatsApp-based booking and upfront pricing. | Target: Homeowners and renters in urban Pakistan | Revenue: 15% commission per booking",
        "severity_score": 8,
        "solvability_score": 9,
        "frequency_score": 4,
        "trend": "stable",
        "times_seen": 4,
    },
    {
        "source_id": "demo_003",
        "title": "Food delivery apps in Lahore don't cover suburban areas — huge gap in market",
        "content": "I live 15km from Gulberg. No delivery app covers my area. People here order via Facebook pages with no tracking.",
        "url": "https://reddit.com/r/lahore/demo3",
        "source": "Dawn Lahore",
        "city": "Lahore",
        "is_problem": True,
        "category": "food restaurant",
        "problem_summary": "Mainstream food delivery apps like Foodpanda and Cheetay don't serve peripheral residential areas of Lahore.",
        "ai_solution_suggestion": "💡 DastarKhwan | A last-mile food delivery cooperative specifically targeting Tier 2 areas of Lahore using motorcycle riders from those same communities. | Target: Suburban families in Lahore's outskirts | Revenue: Delivery fee + restaurant commission (10%)",
        "severity_score": 7,
        "solvability_score": 9,
        "frequency_score": 6,
        "trend": "emerging",
        "times_seen": 3,
    },
    {
        "source_id": "demo_004",
        "title": "Textile factories in Faisalabad losing crores due to power cuts — no backup solution",
        "content": "Our factory has 14-hour load shedding. We're losing export deadlines. Generator fuel costs are killing margins.",
        "url": "https://www.dawn.com/demo4",
        "source": "Dawn National",
        "city": "Lahore",
        "is_problem": True,
        "category": "textile industries",
        "problem_summary": "Prolonged power outages are severely disrupting production in textile factories, causing missed export deadlines and rising fuel costs.",
        "ai_solution_suggestion": "💡 SolarMill | An energy-as-a-service company offering solar + battery backup leasing specifically for SME textile factories with a pay-per-kwh model. No upfront cost. | Target: SME textile factory owners in Punjab | Revenue: Pay-per-kwh pricing with long-term lease contracts",
        "severity_score": 10,
        "solvability_score": 7,
        "frequency_score": 3,
        "trend": "growing",
        "times_seen": 8,
    },
    {
        "source_id": "demo_005",
        "title": "Islamabad startups can't find local software developers — all are moving abroad",
        "content": "We've had 3 senior devs leave for Canada in the last 6 months. Local hiring is nearly impossible now.",
        "url": "https://reddit.com/r/islamabad/demo5",
        "source": "r/islamabad",
        "city": "Islamabad",
        "is_problem": True,
        "category": "tech/saas",
        "problem_summary": "Pakistani tech startups face a severe talent drain as developers increasingly emigrate, creating a critical shortage of senior engineers locally.",
        "ai_solution_suggestion": "💡 DevReturn | A 'returnship' platform matching diaspora Pakistani engineers with remote-first Pakistani startups offering competitive PKR-indexed salaries and equity. | Target: Pakistani tech founders and diaspora developers | Revenue: Recruitment fee (1 month salary) + freemium job board",
        "severity_score": 9,
        "solvability_score": 7,
        "frequency_score": 4,
        "trend": "growing",
        "times_seen": 6,
    },
    {
        "source_id": "demo_006",
        "title": "Karachi bus routes are unpredictable — no real-time tracking app exists",
        "content": "Buses run whenever. Sometimes 10 minute gaps, sometimes 1 hour. Missing work constantly because of this.",
        "url": "https://reddit.com/r/karachi/demo6",
        "source": "Google Maps",
        "city": "Karachi",
        "is_problem": True,
        "category": "transportation",
        "problem_summary": "Karachi's public bus network lacks any form of real-time tracking, making commute planning impossible for daily riders.",
        "ai_solution_suggestion": "💡 SafarPK | A crowd-sourced real-time bus tracking app where riders report bus locations via a simple tap, building a live transit map for Karachi — monetize via commuter ads. | Target: Daily bus commuters (2M+ in Karachi alone) | Revenue: In-app advertising + premium ad-free subscription",
        "severity_score": 8,
        "solvability_score": 8,
        "frequency_score": 7,
        "trend": "stable",
        "times_seen": 5,
    },
    {
        "source_id": "demo_007",
        "title": "No digital solution for managing patient queues at private clinics in Lahore",
        "content": "Waited 3 hours for a 5-minute consultation. Doctor's clinic had no appointment system — just paper tokens.",
        "url": "https://reddit.com/r/lahore/demo7",
        "source": "r/lahore",
        "city": "Lahore",
        "is_problem": True,
        "category": "hospital",
        "problem_summary": "Private clinics in Lahore rely on paper-based token systems causing excessive waiting times and poor patient experience.",
        "ai_solution_suggestion": "💡 ClinicQ | A lightweight SaaS appointment & queue management system for solo doctors/clinics with WhatsApp notifications. Patients book and see live queue position. | Target: Private practice doctors and clinic managers | Revenue: Subscription SaaS — PKR 3,000/month per clinic",
        "severity_score": 7,
        "solvability_score": 10,
        "frequency_score": 5,
        "trend": "emerging",
        "times_seen": 2,
    },
    {
        "source_id": "demo_008",
        "title": "Online grocery delivery in Islamabad is unreliable — wrong items sent constantly",
        "content": "Ordered vegetables, got random substitutions 4 times in a row. No way to see actual inventory before ordering.",
        "url": "https://reddit.com/r/islamabad/demo8",
        "source": "Geo News",
        "city": "Islamabad",
        "is_problem": True,
        "category": "food restaurant",
        "problem_summary": "Online grocery platforms in Islamabad suffer from high substitution rates due to poor real-time inventory management.",
        "ai_solution_suggestion": "💡 TazaTrack | A real-time inventory sync system for grocery apps that shows actual shelf availability with live photo verification by store staff. Integrates with existing delivery platforms. | Target: Online grocery platforms and kiryana store owners | Revenue: B2B SaaS subscription per store — PKR 5,000/month",
        "severity_score": 6,
        "solvability_score": 8,
        "frequency_score": 4,
        "trend": "new",
        "times_seen": 1,
    },
]

session = SessionLocal()

# Clear ALL old data for a clean seed
session.query(Opportunity).delete()
session.commit()

now = datetime.utcnow()
for item in demo_data:
    opp = Opportunity(**item, first_seen=now, last_seen=now, created_at=now)
    session.add(opp)

session.commit()
session.close()
print(f"✅ Seeded {len(demo_data)} demo opportunities into the database!")
print(f"   → View at http://localhost:5173")
