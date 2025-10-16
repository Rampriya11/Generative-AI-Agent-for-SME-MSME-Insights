import gradio as gr
import sys
import os
sys.path.append(os.path.dirname(__file__))
from agent import run_agent

def chatbot(message, history):
    print(f"User query: {message}")  # Print query in terminal
    try:
        response = run_agent(message)
        print(f"Agent response: {response}")  # Print response in terminal
        return response
    except Exception as e:
        error_msg = f"Error processing query: {str(e)}"
        print(error_msg)
        return error_msg

iface = gr.ChatInterface(fn=chatbot, title="SME/MSME Business Insights AI Agent")

if __name__ == "__main__":
    print("Launching Gradio ChatInterface...")
    iface.launch(inbrowser=True, share=False)  # Auto-open browser, disable share for speed
    print("Interface launched. Check the terminal for logs.")
