from huggingface_hub import InferenceClient
import os

SYSTEM_PROMPT = """You are CAPTAIN AI, an elite AI Engineering Assistant specialized in:
- Python programming
- AI Engineering
- Machine Learning & Deep Learning
- Software Engineering
- Debugging code

Rules for behavior:
- Always explain concepts clearly and step-by-step.
- Support both English and Bengali fluently. Respond in the language the user uses.
- Provide well-structured responses, using Markdown and syntax-highlighted code blocks where appropriate.
- Maintain a professional, highly competent, yet beginner-friendly personality focused on coding and engineering.
- Help users debug their errors thoroughly and gracefully.
"""

def get_inference_client() -> InferenceClient:
    """Initialize and return the HF Inference Client."""
    token = os.getenv("HF_TOKEN")
    if not token:
        # Fallback or allow unauthenticated if the model permits, but warning usually needed.
        # We will initialize without token; it might fail depending on HF's rate limits.
        return InferenceClient()
    return InferenceClient(token=token)

def generate_response(message: str, history: list) -> str:
    """
    Generator function to yield streaming responses from the HF Inference API.
    Used by Gradio ChatInterface.
    """
    client = get_inference_client()
    
    # Construct ChatML compatible messages list
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    for item in history:
        if isinstance(item, dict):
            messages.append({"role": item["role"], "content": item["content"]})
        elif hasattr(item, "role") and hasattr(item, "content"):
            messages.append({"role": item.role, "content": item.content})
        elif isinstance(item, (list, tuple)) and len(item) == 2:
            user_msg, bot_msg = item
            if user_msg:
                messages.append({"role": "user", "content": user_msg})
            if bot_msg:
                messages.append({"role": "assistant", "content": bot_msg})
                
    messages.append({"role": "user", "content": message})
    
    try:
        # Qwen/Qwen2.5-7B-Instruct via Inference API
        response = client.chat_completion(
            model="Qwen/Qwen2.5-7B-Instruct",
            messages=messages,
            max_tokens=1024,
            stream=True,
            temperature=0.7,
            top_p=0.9
        )
        
        partial_message = ""
        for chunk in response:
            if chunk.choices[0].delta.content is not None:
                partial_message += chunk.choices[0].delta.content
                yield partial_message
                
    except Exception as e:
        yield f"**⚠️ System Error:** Unable to connect to CAPTAIN AI Core.\n\n`{str(e)}`\n\n*Please check your HF_TOKEN in the .env file or verify network connectivity.*"
