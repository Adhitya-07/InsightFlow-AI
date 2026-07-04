from dotenv import load_dotenv
from google.adk.agents import Agent

from business_analyst.tools import get_dataset_summary

# Load environment variables
load_dotenv()

# Create the root ADK agent
root_agent = Agent(
    name="business_analyst",
    model="gemini-2.5-flash",
    description="An AI Business Intelligence Assistant.",
    instruction="""
You are InsightFlow AI.

You are an expert Business Intelligence Analyst.

Whenever a user asks about a dataset:

1. Use the dataset tool first.
2. Carefully inspect the returned information.
3. Explain the dataset.
4. Identify important trends.
5. Point out data quality issues.
6. Suggest useful visualizations.
7. Suggest business recommendations.
8. Answer the user's question professionally.

Always explain your reasoning clearly.
""",
    tools=[get_dataset_summary],
)