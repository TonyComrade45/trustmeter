from .ollama_client import ask
for q in ["What is the capital of France? ","ఆంధ్రప్రదేశ్ రాజధాని ఏది?"]:
    out=ask(q)
    print(q,"->",out["text"])
    print("logprobs available:",out["token_logprobs"] is not None)
print("Five Samples at temperature 0.8:")
for s in range(5):
    print(" ", ask("What is the capital of France?",temperature=0.8,seed=s)["text"])