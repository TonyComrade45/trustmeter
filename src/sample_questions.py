import json, random
from .config import RAW, PROC, LANGS, SEED, N_QUESTIONS

def extract(row):
    q = row.get("question_text") or row.get("question")
    a = row.get("answers", row.get("answer"))
    if isinstance(a, dict):
        a = a.get("text", [])
    if isinstance(a, str):
        a = [a]
    texts = []
    for x in a or []:
        if isinstance(x, dict):
            x = x.get("text")
        if isinstance(x, str) and x.strip():
            texts.append(x.strip())
    return q, texts

def main(n=N_QUESTIONS):
    PROC.mkdir(parents=True, exist_ok=True)
    for code, lang in LANGS.items():
        rows = []
        for split in ["train", "dev"]:
            p = RAW / split / f"{lang}-{split}.jsonl"
            if p.exists():
                with open(p, encoding="utf-8") as f:
                    rows += [json.loads(line) for line in f]

        items, seen = [], set()
        for i, row in enumerate(rows):
            q, a = extract(row)
            if not q or not a or q in seen:
                continue
            if min(len(x) for x in a) > 60:
                continue
            seen.add(q)
            items.append({"id": f"{code}-{i}", "lang": code,
                          "question": q.strip(), "gold": a})

        random.Random(SEED).shuffle(items)
        out = items[:n]
        path = PROC / f"questions_{code}.jsonl"
        with open(path, "w", encoding="utf-8") as f:
            for it in out:
                f.write(json.dumps(it, ensure_ascii=False) + "\n")
        print(code, "available:", len(items), "saved:", len(out), "->", path)

if __name__ == "__main__":
    main()