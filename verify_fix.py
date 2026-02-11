
import sys
import os
import json
sys.path.append('/app')
from src.ollama_client import OllamaClient
from src.config import OllamaConfig

# Configure to hit the internal orchestrator
config = OllamaConfig(
    llm_model="llama3.1",
    ollama_host="http://ollama-orchestrator:11434"
)
client = OllamaClient(config)

content = "The system authentication layer uses OAuth2 for secure access control."
subsystems = ["security", "technical_architecture", "admin"]
categories = ["architecture", "implementation", "guide"]

print(f"Testing classification with model: {config.llm_model}...")
try:
    response = client.classify(content, subsystems, categories)
    if response.success:
        print("SUCCESS! Valid JSON received:")
        print(json.dumps(response.parsed, indent=2))
        sys.exit(0)
    else:
        print(f"FAILED. Error: {response.error}")
        print(f"Raw: {response.raw_text}")
        sys.exit(1)
except Exception as e:
    print(f"CRASHED: {e}")
    sys.exit(1)
