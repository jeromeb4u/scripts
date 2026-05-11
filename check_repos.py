import sys, json
d = json.load(sys.stdin)
print(f'name={d["name"]} size={d["size"]} pushed={d["pushed_at"]} desc={d["description"]}')