# CAPTAIN AI - Professional Engineering Assistant

CAPTAIN AI is a professional AI engineering assistant designed to help with Python programming, Machine Learning, Deep Learning, Software Architecture, and Code Debugging. It features a futuristic dark dashboard UI and supports both English and Bengali natively.

## 🚀 Features

1. **ChatGPT-style Interface**: Intuitive chat UI built with Gradio.
2. **Real-time AI Responses**: Streaming generation utilizing Hugging Face Inference API.
3. **Futuristic UI**: Custom dark glassmorphism dashboard styling.
4. **Markdown & Syntax Highlighting**: Fully formatted code blocks and markdown rendering.
5. **Session Management**: Clear chat, Undo, Retry, and Copy response buttons.
6. **Multilingual Support**: Fluent in English and Bengali.

## 🛠️ Tech Stack

- **Backend**: Python, Gradio
- **AI Model**: Qwen/Qwen2.5-7B-Instruct (via Hugging Face API)
- **Environment**: python-dotenv

## ⚙️ Setup & Installation

### 1. Clone the repository

Ensure you have your files in a directory `CAPTAIN-AI`.

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Setup Environment Variables

In the root folder, edit the `.env` file and replace the placeholder with your actual Hugging Face token:

```
HF_TOKEN=your_huggingface_token_here
```
> *You can generate an HF token from your Hugging Face account settings > Access Tokens.*

### 4. Run the Application

Execute the following command to start CAPTAIN AI locally:

```bash
python app.py
```

The server will start, and you can view the application in your browser at `http://localhost:7860`.

## ☁️ Deployment on Hugging Face Spaces

This application is structurally fully ready to be deployed on Hugging Face Spaces using the Gradio SDK.
1. Create a new Space on Hugging Face and choose **Gradio**.
2. Upload all the files from this directory.
3. Go to the Space **Settings** and add your `HF_TOKEN` in the **Secrets** section.
4. The application will build and run automatically!
