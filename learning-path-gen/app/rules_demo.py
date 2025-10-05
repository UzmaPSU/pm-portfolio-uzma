import csv

def load(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))

modules = load("modules.csv")
profiles = load("profiles.csv")

def recommend(goal_topic, skill_level):
    recs = [m for m in modules if m['topic']==goal_topic and m['difficulty'] in ('beginner', skill_level)]
    return recs[:3]

for p in profiles:
    print(p['id'], recommend(p['goal_topic'], p['skill_level']))
