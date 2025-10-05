# Personalized Learning Path Generator

A lightweight prototype that recommends learning modules based on goals and performance signals.

## Approach
Start rules-based → add matrix factorization later. Evaluate top-N precision/recall with a small harness.

## Run (rules demo)
```bash
python app/rules_demo.py
```

## Data
- `modules.csv`: id, topic, difficulty, est_minutes
- `profiles.csv`: id, goal_topic, skill_level
