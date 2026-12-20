from pathlib import Path

ROOT =Path(__file__).resolve().parent.parent
RAW = ROOT/ "data" /"raw"
PROC =ROOT /"data"/ "processed"
RESULTS =ROOT /"results"
MODELS =ROOT/"models"

MODEL_NAME ="qwen2.5:3b"
OLLAMA_URL="http://localhost:11434"
SEED=42
N_QUESTIONS=300
LANGS={"en":"english","te":"telugu"}
