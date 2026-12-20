import json,sys
path=sys.argv[1]
with open(path,encoding="utf-8") as f:
    rows=[json.loads(line) for line in f]
print(len(rows),"rows")
print("keys",list(rows[0].keys()))
print(json.dumps(rows[0],ensure_ascii=False,indent=2)[:1500])
