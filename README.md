# 🔎 Local Problem Finder Agent
> An autonomous AI agent that scans Reddit, news feeds, and community sources daily to surface real business problems and generate startup ideas — focused on Pakistan.

---

## 🚀 Quick Start (3 Terminals)

### Terminal 1 — FastAPI Backend
```bash
cd "local problem finder"
uvicorn api:app --reload --port 8000
```

### Terminal 2 — React Dashboard
```bash
cd "local problem finder/frontend"
npm run dev
# Open: http://localhost:5173
```

### Terminal 3 — Autonomous Daily Agent
```bash
cd "local problem finder"
python scheduler.py
# Runs immediately, then every day at 8:00 AM (PKT)
```

---

## 🔑 Setup (First Time Only)

1. Copy `.env.example` to `.env` and fill in your API keys:
   ```bash
   cp .env.example .env
   ```

2. Get Reddit API keys (free, 10 minutes):
   → https://www.reddit.com/prefs/apps (create "script" app)

3. Get HuggingFace token (free):
   → https://huggingface.co/settings/tokens

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   cd frontend && npm install
   ```

---

## 🤖 How It Works

```
scheduler.py  ──runs daily──►  main.py  (the pipeline)
                                  │
                      ┌───────────┼───────────┐
                      ▼           ▼           ▼
               reddit_scraper  rss_scraper   (more sources)
                      │           │
                      └─────┬─────┘
                            ▼
                       classifier.py
                     (HuggingFace LLM)
                            │
                  ┌─────────┼──────────┐
                  ▼         ▼          ▼
             is_problem?  category  scores
             severity     solvability  ai_solution
                            │
                       database.py
                      (SQLite DB)
                            │
                 ┌──────────┴──────────┐
                 ▼                     ▼
           dashboard.py          report_generator.py
         (React + FastAPI)      (PDF + Excel report)
```

---

## 🎯 Target Categories
| Category | Focus |
|----------|-------|
| 🏥 Hospital | Healthcare gaps, medicine shortages, clinic issues |
| 🧵 Textile | Factory problems, supply chain, energy |
| 🏠 Home Service | Repair, cleaning, maintenance gaps |
| 🍽️ Food & Restaurant | Delivery, quality, access gaps |
| 💻 Tech / SaaS | Digital gaps, software needs |
| 🚌 Transportation | Commute, logistics, mobility |

---

## 📂 Project Files
| File | Purpose |
|------|---------|
| `scheduler.py` | **The autonomous agent** — runs daily |
| `main.py` | Single pipeline run |
| `api.py` | FastAPI REST backend |
| `database.py` | SQLite data layer |
| `reddit_scraper.py` | Reddit source |
| `rss_scraper.py` | News RSS feeds |
| `classifier.py` | HuggingFace LLM classification |
| `report_generator.py` | PDF + Excel exports |
| `seed_demo.py` | Load demo data |
| `frontend/` | React dashboard |

---

## 📊 Dashboard Features
- Filter by **City** (Karachi, Lahore, Islamabad)
- Filter by **Category** (6 industries)
- **Search** across problems and AI solutions
- **Sort** by Total Score, Severity, or Solvability
- **Opportunity Cards** with AI startup idea suggestions
- Live **KPI stats** at a glance
