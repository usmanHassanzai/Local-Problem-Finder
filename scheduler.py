"""
scheduler.py — The autonomous daily agent runner.
Start this once and it will automatically scan for problems every day.

Usage: python scheduler.py
"""

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime
import subprocess
import sys
import os

scheduler = BlockingScheduler(timezone="Asia/Karachi")

def run_pipeline():
    """Runs the full problem-finding + startup idea pipeline."""
    print(f"\n{'='*60}")
    print(f" AGENT RUNNING — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    result = subprocess.run(
        [sys.executable, "main.py"],
        cwd=script_dir,
        capture_output=False
    )
    
    if result.returncode == 0:
        print(f"\n Pipeline complete. Dashboard updated.")
        # Also generate the report
        subprocess.run([sys.executable, "report_generator.py"], cwd=script_dir)
        print(f" Reports regenerated.")
    else:
        print(f"\n Pipeline encountered an error (exit code {result.returncode}).")
    
    print(f"{'='*60}\n")


def main():
    print(" Local Problem Finder Agent — Autonomous Scheduler")
    print("━" * 60)
    print(" The agent will run daily at 08:00 AM (Pakistan time)")
    print(" Cities: Karachi, Lahore, Islamabad")
    print(" Categories: Hospital, Textile, Home Service, Food,")
    print("               Tech/SaaS, Transportation")
    print("━" * 60)
    print("Running first scan immediately...")
    print("Press Ctrl+C at any time to stop.\n")
    
    # Run immediately on startup
    run_pipeline()
    
    # Then schedule daily at 8am Pakistan time
    scheduler.add_job(
        run_pipeline,
        trigger=CronTrigger(hour=8, minute=0),
        id="daily_problem_scan",
        name="Daily Problem & Startup Idea Scan",
        replace_existing=True
    )
    
    print(f" Next scheduled run: Tomorrow at 08:00 AM (PKT)")
    print(f"   Dashboard → http://localhost:5173")
    print(f"   API       → http://localhost:8000\n")
    
    try:
        scheduler.start()
    except KeyboardInterrupt:
        print("\n Scheduler stopped by user.")
        scheduler.shutdown()


if __name__ == "__main__":
    main()
