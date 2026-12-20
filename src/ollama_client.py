import requests
from .config import OLLAMA_URL, MODEL_NAME

PROMPT = (
    "Answer the question with a short phrase. Do not explain.\n"
    "Question: {q}\nAnswer:"
)

def ask(question, temperature=0.0, model=MODEL_NAME, num_predict=64,
        logprobs=True, seed=None):
    opts = {"temperature": temperature, "num_predict": num_predict}
    if seed is not None:
        opts["seed"] = seed
    payload = {
        "model": model,
        "prompt": PROMPT.format(q=question),
        "stream": False,
        "options": opts,
    }
    if logprobs:
        payload["logprobs"] = True
    r = requests.post(f"{OLLAMA_URL}/api/generate", json=payload, timeout=180)
    r.raise_for_status()
    data = r.json()
    lp = data.get("logprobs")
    token_logprobs = [t["logprob"] for t in lp] if lp else None
    return {"text": data["response"].strip(), "token_logprobs": token_logprobs}