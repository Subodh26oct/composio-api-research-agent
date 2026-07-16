import json

with open("raw_results.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Total apps in raw_results.json: {len(data)}")
categories = {}
for name, info in data.items():
    cat = info["category"]
    categories[cat] = categories.get(cat, 0) + 1

for cat, count in sorted(categories.items()):
    print(f"- {cat}: {count} apps")
