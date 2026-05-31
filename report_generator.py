import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Opportunity
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os

def generate_reports():
    print("Generating Reports...")
    engine = create_engine('sqlite:///problem_database.db')
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    
    opportunities = session.query(Opportunity).all()
    session.close()
    
    if not opportunities:
        print("No data in DB. Cannot generate report.")
        return
        
    data = []
    for opp in opportunities:
        total_score = (opp.severity_score or 0) + (opp.solvability_score or 0) + (opp.frequency_score or 0)
        data.append({
            "City": opp.city,
            "Category": opp.category,
            "Source": opp.source,
            "Title": opp.title,
            "Problem": opp.problem_summary,
            "Solution": opp.ai_solution_suggestion,
            "Severity": opp.severity_score,
            "Solvability": opp.solvability_score,
            "Frequency": opp.frequency_score,
            "Total Score": total_score,
            "Trend": opp.trend,
            "Times Seen": opp.times_seen,
            "URL": opp.url
        })
        
    df = pd.DataFrame(data)
    df = df.sort_values(by="Total Score", ascending=False)
    
    # Export to Excel
    excel_path = "opportunity_report.xlsx"
    df.to_excel(excel_path, index=False)
    print(f"Excel report saved to {excel_path}")
    
    # Export to PDF
    pdf_path = "opportunity_report.pdf"
    doc = SimpleDocTemplate(pdf_path, pagesize=letter)
    styles = getSampleStyleSheet()
    Story = []
    
    Story.append(Paragraph("Local Problem Finder - Weekly Digest", styles['Title']))
    Story.append(Spacer(1, 12))
    
    for _, row in df.head(10).iterrows(): # Top 10 for PDF
        Story.append(Paragraph(f"<b>[{row['Total Score']} Score] {row['Title']}</b>", styles['Heading2']))
        Story.append(Paragraph(f"<b>City:</b> {row['City']} | <b>Category:</b> {row['Category']} | <b>Trend:</b> {row['Trend'].upper()}", styles['Normal']))
        Story.append(Spacer(1, 6))
        Story.append(Paragraph(f"<b>Problem:</b> {row['Problem']}", styles['Normal']))
        
        # Clean up the solution formatting
        sol = str(row['Solution']).replace(' | ', '<br/>• ')
        Story.append(Paragraph(f"<b>AI Startup Idea:</b><br/>• {sol}", styles['Normal']))
        
        Story.append(Paragraph(f"<b>Link:</b> <a href='{row['URL']}'>{row['URL']}</a>", styles['Normal']))
        Story.append(Spacer(1, 12))

    doc.build(Story)
    print(f"PDF report saved to {pdf_path}")

if __name__ == "__main__":
    generate_reports()
