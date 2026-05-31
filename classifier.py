import os
from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

load_dotenv()


class ClassificationResult(BaseModel):
    is_problem: bool = Field(
        description="True if the post describes a complaint, gap, or problem."
    )
    category: str = Field(
        description="The category of the problem. Must be one of: hospital, textile industries, Home service, food restaurant, tech/saas, transportation, or None if not a problem."
    )
    summary: str = Field(
        description="A brief 1-sentence summary of the core problem."
    )
    severity_score: int = Field(
        description="Score from 1 to 10 indicating the emotional intensity or severity of the complaint."
    )
    solvability_score: int = Field(
        description="Score from 1 to 10 indicating how well technology or a new business could solve this problem."
    )
    startup_idea_name: str = Field(
        description="A catchy 2-4 word startup name for a business that could solve this problem."
    )
    startup_idea_description: str = Field(
        description="A 3-4 sentence description of the startup idea: what it does, who it targets, how it makes money, and why it would work in Pakistan."
    )
    target_customer: str = Field(
        description="Who would pay for this solution? e.g. 'hospital administrators', 'homeowners', 'daily commuters'"
    )
    revenue_model: str = Field(
        description="How would this startup make money? e.g. 'subscription SaaS', 'commission per booking', 'freemium'"
    )


def get_classifier_chain():
    """Initialize the HuggingFace LLM chain for classification and startup idea generation."""
    llm = HuggingFaceEndpoint(
        repo_id="meta-llama/Llama-3.2-3B-Instruct",
        task="text-generation",
        temperature=0.2,
        max_new_tokens=700,
    )

    model = ChatHuggingFace(llm=llm)
    parser = JsonOutputParser(pydantic_object=ClassificationResult)

    prompt = PromptTemplate(
        template="""You are an expert AI business analyst specializing in identifying startup opportunities from community complaints in Pakistan.

IMPORTANT INSTRUCTIONS:
1. The text may contain Roman Urdu (e.g., "bijli nahi hai yaar", "pani ka masla hai", "doctor ne ghoor se nahi dekha"). You MUST understand Roman Urdu and mixed English-Urdu text.
2. Analyze the following post and determine if it describes a problem, complaint, or gap in services.
3. If it is a problem, categorize it into ONE of:
   - hospital (healthcare, medicine, doctors, clinics)
   - textile industries (factories, fabrics, exports, manufacturing)
   - Home service (repairs, plumbing, electrician, cleaning, maintenance)
   - food restaurant (delivery, restaurants, groceries, food quality)
   - tech/saas (software, apps, digital gaps, developer shortage)
   - transportation (buses, rickshaws, roads, commute, logistics)
   - None (if it doesn't fit or isn't a problem)

4. Rate severity (1-10): How badly does this affect people's daily lives?
5. Rate solvability (1-10): How feasible is it to solve with technology or a new business?
6. Generate a REAL startup idea: Give it a catchy name, describe what it does, who the target customer is, and how it makes money. Think like a Pakistani entrepreneur.

Post Title: {title}
Post Content: {text}

{format_instructions}
""",
        input_variables=["title", "text"],
        partial_variables={
            "format_instructions": parser.get_format_instructions()
        },
    )

    chain = prompt | model | parser
    return chain


def classify_post(post, chain):
    """Classify a single post and generate a startup idea."""
    try:
        text = post.get("text", "")
        if len(text) > 1500:
            text = text[:1500] + "..."

        result = chain.invoke({"title": post["title"], "text": text})
        return result
    except Exception as e:
        print(f"  ✗ Classification error for '{post.get('title', '')[:40]}': {e}")
        return {
            "is_problem": False,
            "category": "None",
            "summary": "",
            "severity_score": 0,
            "solvability_score": 0,
            "startup_idea_name": "",
            "startup_idea_description": "",
            "target_customer": "",
            "revenue_model": "",
        }
