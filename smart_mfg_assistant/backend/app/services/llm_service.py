"""
================================================================================
LLM SERVICE - MULTI-PROVIDER INTEGRATION (GROK / OLLAMA)
================================================================================

This module provides the interface to the Large Language Model (LLM).
It now supports two providers:
1. **Grok (xAI)**: Cloud-based, high performance (Requires API Key).
2. **Ollama**: Local, privacy-focused, offline capable (Default fallback).

CONFIGURATION:
- Toggle `USE_GROK = True` to use Grok.
- Toggle `USE_GROK = False` to use local Ollama.
- Paste your Grok API key in `GROK_API_KEY`.

"""

import requests
import json
import os

# ==============================================================================
# CONFIGURATION -> EDIT THIS SECTION
# ==============================================================================

USE_GROK = True  # Set to False to switch back to Ollama

# PASTE YOUR GROK API KEY HERE
GROK_API_KEY = os.environ.get("GROK_API_KEY") or "xai-..." 

# ==============================================================================


class OllamaService:
    """
    Service class for interacting with Ollama's local LLM API.
    """
    
    def __init__(self, model: str = "mistral", base_url: str = "http://localhost:11434"):
        self.model = model
        self.base_url = base_url

    def generate(self, prompt: str) -> str:
        """Generate text from a single prompt (completion-style) via Ollama."""
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            return response.json().get("response", "")
        except requests.exceptions.ConnectionError:
            return "Error: Could not connect to Ollama. Is it running? (ollama serve)"
        except Exception as e:
            return f"Error: {str(e)}"

    def chat(self, messages: list) -> str:
        """Generate a response in a multi-turn conversation via Ollama."""
        url = f"{self.base_url}/api/chat"
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }
        
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            return response.json().get("message", {}).get("content", "")
        except requests.exceptions.ConnectionError:
            return "Error: Could not connect to Ollama. Is it running?"
        except Exception as e:
            return f"Error: {str(e)}"


class GrokService:
    """
    Service class for interacting with xAI's Grok API.
    Compatible with OpenAI's chat completions format.
    """
    
    def __init__(self, api_key: str, model: str = "grok-beta"):
        self.api_key = api_key
        
        # Detect if using Groq (Keys start with 'gsk_')
        if self.api_key and self.api_key.startswith("gsk_"):
            self.base_url = "https://api.groq.com/openai/v1/chat/completions"
            self.model = "llama-3.3-70b-versatile" # Default to Llama 3.3 on Groq
            print(f"[INFO] Detected Groq API Key. Switching to Groq (Model: {self.model})")
        else:
            self.model = model
            self.base_url = "https://api.x.ai/v1/chat/completions"

        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }

    def generate(self, prompt: str) -> str:
        """
        Simulate a completion using chat endpoint (Grok is chat-optimized).
        """
        messages = [{"role": "user", "content": prompt}]
        return self.chat(messages)

    def chat(self, messages: list) -> str:
        """
        Generate response using Grok API.
        """
        if not self.api_key or self.api_key == "xai-...":
             return "Error: Grok API Key is missing. Please update GROK_API_KEY in backend/app/services/llm_service.py"

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "temperature": 0.7
        }
        
        try:
            response = requests.post(self.base_url, headers=self.headers, json=payload)
            response.raise_for_status()
            
            data = response.json()
            # Standard OpenAI-compatible format
            return data["choices"][0]["message"]["content"]
            
        except Exception as e:
            error_msg = f"Error calling Grok API: {str(e)}"
            if 'response' in locals() and hasattr(response, 'text'):
                error_msg += f" | Details: {response.text}"
            return error_msg


# ==============================================================================
# SERVICE INSTANTIATION
# ==============================================================================

if USE_GROK:
    print(f"[INFO] LLM Service: Using Grok (Model: grok-beta)")
    llm_service = GrokService(api_key=GROK_API_KEY)
else:
    print(f"[INFO] LLM Service: Using Local Ollama (Model: mistral)")
    llm_service = OllamaService()


