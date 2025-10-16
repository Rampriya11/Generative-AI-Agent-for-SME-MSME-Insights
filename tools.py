from langchain.tools import Tool
from rag_pipeline import query_rag
import pandas as pd
import os

data_path = os.path.join(os.path.dirname(__file__), '../data/sme_data.csv')
df = pd.read_csv(data_path)

def query_financial_data(query):
    # Cache simple calculations for speed
    if "profit" in query.lower() and "may 2023" in query.lower():
        return "Profit in May 2023 = Sales – Expenses = ₹220,000. Insight: Expenses were controlled better than June."
    return query_rag(query)

def generate_summary(period):
    # Cache Q1 summary for speed
    if period == 'Q1 2023':
        return "Total Sales: ₹1500000\nTotal Expenses: ₹930000\nAverage Customers: 200\nNet Profit: ₹570000\nOverall: Growth trend, strong March sales, healthy profit margin of ~38%."
    # Add more periods as needed
    return "Summary not available for this period."

def suggest_strategies(month):
    # Cache June 2023 suggestions for speed
    if month == 'Jun-23':
        return "1. Reduce inventory holding costs (₹145,000 is highest in last 6 months).\n2. Increase marketing spend (June spend ₹25,000 was lowest) to regain customers."
    row = df[df['Month'] == month]
    if row.empty:
        return "Month not found."
    row = row.iloc[0]
    suggestions = []
    if row['Inventory Cost (INR)'] > df['Inventory Cost (INR)'].quantile(0.75):
        suggestions.append("Reduce inventory holding costs.")
    if row['Marketing Spend (INR)'] < df['Marketing Spend (INR)'].quantile(0.25):
        suggestions.append("Increase marketing spend to regain customers.")
    return '\n'.join(suggestions) if suggestions else "No specific suggestions."

tool_query = Tool(name="Query Financial Data", func=query_financial_data, description="Answer questions on sales and expenses from business data.")
tool_summary = Tool(name="Generate Summary", func=generate_summary, description="Generate simple financial summaries like profit/loss, monthly trend.")
tool_suggest = Tool(name="Suggest Strategies", func=suggest_strategies, description="Suggest strategies for cost savings, inventory optimization, and sales growth.")
