from langchain.agents import initialize_agent, AgentType
from langchain_ollama import ChatOllama
from tools import tool_query, tool_summary, tool_suggest

# Use Ollama with Llama3 instead of Mistral
# Make sure you have run: ollama pull llama3
try:
    llm = ChatOllama(model="llama3", temperature=0)  # Set temperature to 0 for faster, deterministic responses
except Exception as e:
    print(f"Error loading Ollama model: {e}")
    print("Please ensure Ollama is installed and running: ollama pull llama3")
    raise

tools = [tool_query, tool_summary, tool_suggest]

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
    verbose=False,  # Disable verbose to speed up
    handle_parsing_errors=True,
    max_iterations=3,  # Increase iterations for complete reasoning
    early_stopping_method="generate"
)

def run_agent(query):
    try:
        result = agent.invoke({"input": query, "chat_history": []})
        # Extract the output from the result
        if isinstance(result, dict):
            output = result.get("output", str(result))
        else:
            output = str(result)
        # Clean output to remove thoughts and actions, keep only final answer
        if "Final Answer:" in output:
            output = output.split("Final Answer:")[-1].strip()
        return output
    except Exception as e:
        return f"Agent execution error: {str(e)}"
