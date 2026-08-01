import json
import os

DATA_DIR = "data"

def load_json(file_name):
    path = os.path.join(DATA_DIR, file_name)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

archetypes = {item["id"] for item in load_json("archetypes.json")}
sites = {item["id"] for item in load_json("sites.json")}
tasks = {item["id"] for item in load_json("tasks.json")}
problems = {item["id"] for item in load_json("problems.json")}
echo_cards = {item["id"] for item in load_json("echo_cards.json")}
archetype_sites = load_json("archetype_sites.json")

errors = []

for item in archetype_sites:
    if item["archetype_id"] not in archetypes:
        errors.append(f"archetype_sites: {item['id']} references invalid archetype_id {item['archetype_id']}")
    if item["site_id"] not in sites:
        errors.append(f"archetype_sites: {item['id']} references invalid site_id {item['site_id']}")

for item in load_json("tasks.json"):
    if item["site_id"] not in sites:
        errors.append(f"tasks: {item['id']} references invalid site_id {item['site_id']}")

for item in load_json("problems.json"):
    if item["task_id"] not in tasks:
        errors.append(f"problems: {item['id']} references invalid task_id {item['task_id']}")

for item in load_json("echo_cards.json"):
    if item["task_id"] not in tasks:
        errors.append(f"echo_cards: {item['id']} references invalid task_id {item['task_id']}")

if errors:
    print("❌ 发现外键引用错误:")
    for e in errors:
        print(f"  - {e}")
else:
    print("✅ 所有外键引用验证通过！")
    print(f"  archetypes: {len(archetypes)}")
    print(f"  sites: {len(sites)}")
    print(f"  archetype_sites (M2M): {len(archetype_sites)}")
    print(f"  tasks: {len(tasks)}")
    print(f"  problems: {len(problems)}")
    print(f"  echo_cards: {len(echo_cards)}")
