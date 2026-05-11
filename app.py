import os
import gradio as gr
from dotenv import load_dotenv
from chatbot import generate_response

# Load environment variables
load_dotenv()

# Define Custom CSS for a dark, futuristic AI dashboard look
custom_css = """
:root {
    --bg-color: #020617;
    --panel-bg: rgba(15, 23, 42, 0.6);
    --accent: #38bdf8;
    --accent-hover: #0ea5e9;
    --text-main: #f8fafc;
}

body, .gradio-container {
    background: radial-gradient(circle at 50% 0%, #1e293b 0%, #020617 100%) !important;
    color: var(--text-main) !important;
    font-family: 'Inter', 'Segoe UI', Roboto, 'Noto Sans Bengali', sans-serif !important;
}

/* Sidebar styling */
.sidebar {
    background: var(--panel-bg) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border-right: 1px solid rgba(56, 189, 248, 0.2) !important;
    padding: 24px !important;
    border-radius: 16px 0 0 16px !important;
    box-shadow: inset -5px 0 20px rgba(0, 0, 0, 0.2) !important;
    height: 100% !important;
}

/* Main chat styling */
.main-chat {
    background: rgba(15, 23, 42, 0.3) !important;
    backdrop-filter: blur(10px) !important;
    border-radius: 0 16px 16px 0 !important;
    border: 1px solid rgba(56, 189, 248, 0.1) !important;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3) !important;
    padding: 20px !important;
}

/* Header Text */
h1, h2, h3 {
    color: var(--accent) !important;
    text-shadow: 0 0 12px rgba(56, 189, 248, 0.5) !important;
    letter-spacing: 0.5px !important;
}

/* Chat bubble styling */
.message-wrap {
    background: transparent !important;
}

.user {
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.15), rgba(2, 132, 199, 0.05)) !important;
    border: 1px solid rgba(56, 189, 248, 0.3) !important;
    box-shadow: 0 4px 15px rgba(14, 165, 233, 0.1) !important;
    border-radius: 16px 16px 0 16px !important;
}

.bot {
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.8), rgba(15, 23, 42, 0.9)) !important;
    border: 1px solid rgba(148, 163, 184, 0.2) !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    border-radius: 16px 16px 16px 0 !important;
}

/* Inputs and Buttons */
.textbox, textarea {
    background: rgba(15, 23, 42, 0.8) !important;
    border: 1px solid rgba(56, 189, 248, 0.4) !important;
    border-radius: 8px !important;
    color: #fff !important;
    box-shadow: inset 0 2px 4px rgba(0,0,0,0.2) !important;
}

.textbox:focus-within {
    border-color: var(--accent) !important;
    box-shadow: 0 0 10px rgba(56, 189, 248, 0.3), inset 0 2px 4px rgba(0,0,0,0.2) !important;
}

button.primary {
    background: linear-gradient(90deg, #0ea5e9, #2563eb) !important;
    border: none !important;
    box-shadow: 0 0 10px rgba(14, 165, 233, 0.5) !important;
    transition: all 0.3s ease !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
    font-weight: bold !important;
    color: #fff !important;
}

button.primary:hover {
    box-shadow: 0 0 20px rgba(14, 165, 233, 0.8) !important;
    transform: translateY(-1px) !important;
}

button.secondary {
    background: rgba(30, 41, 59, 0.8) !important;
    border: 1px solid rgba(148, 163, 184, 0.3) !important;
    color: #cbd5e1 !important;
    transition: all 0.3s ease !important;
}

button.secondary:hover {
    background: rgba(51, 65, 85, 0.9) !important;
    border-color: rgba(148, 163, 184, 0.5) !important;
    color: #fff !important;
}

/* Status dots animation */
@keyframes pulse {
    0% { opacity: 1; text-shadow: 0 0 5px #22c55e; }
    50% { opacity: 0.5; text-shadow: none; }
    100% { opacity: 1; text-shadow: 0 0 5px #22c55e; }
}
.status-dot {
    color: #22c55e;
    animation: pulse 2s infinite;
}
"""

with gr.Blocks() as demo:
    with gr.Row():
        # Sidebar Column
        with gr.Column(scale=1, elem_classes=["sidebar"]):
            gr.Markdown("# CAPTAIN AI")
            gr.Markdown("### SYSTEM STATUS")
            gr.Markdown("- **Core**: Online <span class='status-dot'>🟢</span>\n- **Model**: Qwen2.5-7B\n- **Latency**: Optimal\n- **Lang**: EN / BN")
            gr.Markdown("###  EXPERTISE")
            gr.Markdown("- Python & AI Engineering\n- Machine Learning\n- Deep Learning\n- Debugging Code\n- Software Architecture")
            gr.Markdown("---")
            gr.Markdown("### TIPS")
            gr.Markdown("Ask me to explain a concept step-by-step or paste your code for debugging. I support markdown and syntax highlighting.")
            gr.Markdown("---")
            gr.Markdown("*Deployable on Hugging Face Spaces.*")
            
        # Main Chat Column
        with gr.Column(scale=4, elem_classes=["main-chat"]):
            chat = gr.ChatInterface(
                fn=generate_response,
                chatbot=gr.Chatbot(
                    avatar_images=(None, "assets/avatar.png"),
                    elem_id="chatbox",
                    height=650
                ),
                textbox=gr.Textbox(placeholder="Initializing connection... Type your engineering queries here.", container=False, scale=7)
            )

if __name__ == "__main__":
    # Launch the Gradio app
    demo.launch(server_name="0.0.0.0", server_port=7860, share=False, theme=gr.themes.Base(), css=custom_css)