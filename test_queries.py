from src.agent import run_agent
from src.tools import tool_query, tool_summary, tool_suggest

# Test the 3 sample queries
queries = [
    "What was the profit in May 2023?",
    "Suggest 2 strategies to improve profits in June 2023.",
    "Summarize business performance in Q1 2023."
]

print("Testing sample queries:")
for query in queries:
    print(f"\nQuery: {query}")
    response = run_agent(query)
    print(f"Response: {response}")
    print("-" * 50)
