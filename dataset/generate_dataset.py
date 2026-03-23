"""
Script to generate a synthetic career dataset for training the ML model.
Run this once to create career_dataset_v2.csv
"""

import numpy as np
import pandas as pd

np.random.seed(42)
N = 2000

def generate_dataset():
    records = []

    for _ in range(N):
        # Randomly pick a career domain first, then generate features consistent with it
        career = np.random.choice([0, 1, 2, 3, 4], p=[0.25, 0.20, 0.20, 0.20, 0.15])

        # Stream logic
        if career == 0:   # Technology
            stream = np.random.choice([0, 1], p=[0.85, 0.15])
        elif career == 1:  # Medical
            stream = 0
        elif career == 2:  # Commerce
            stream = np.random.choice([0, 1, 2], p=[0.1, 0.80, 0.10])
        elif career == 3:  # Arts
            stream = np.random.choice([0, 1, 2], p=[0.1, 0.2, 0.70])
        else:              # Defence
            stream = np.random.choice([0, 1, 2], p=[0.55, 0.25, 0.20])

        # Marks — defaults 0
        math = physics = chemistry = biology = language = 0
        accountancy = business = economics = 0
        history = political_science = geography = sociology = psychology = 0

        if stream == 0:  # Science
            math = int(np.clip(np.random.normal(70, 15), 0, 100))
            physics = int(np.clip(np.random.normal(65, 15), 0, 100))
            chemistry = int(np.clip(np.random.normal(65, 15), 0, 100))
            biology = int(np.clip(np.random.normal(60, 15), 0, 100)) if career == 1 else int(np.clip(np.random.normal(50, 20), 0, 100))
            language = int(np.clip(np.random.normal(68, 12), 0, 100))

        elif stream == 1:  # Commerce
            accountancy = int(np.clip(np.random.normal(70, 15), 0, 100))
            business = int(np.clip(np.random.normal(65, 15), 0, 100))
            economics = int(np.clip(np.random.normal(65, 15), 0, 100))
            language = int(np.clip(np.random.normal(68, 12), 0, 100))
            math = int(np.clip(np.random.normal(60, 15), 0, 100))

        elif stream == 2:  # Arts
            history = int(np.clip(np.random.normal(65, 15), 0, 100))
            political_science = int(np.clip(np.random.normal(65, 15), 0, 100))
            geography = int(np.clip(np.random.normal(60, 15), 0, 100))
            sociology = int(np.clip(np.random.normal(65, 15), 0, 100))
            psychology = int(np.clip(np.random.normal(65, 15), 0, 100))
            language = int(np.clip(np.random.normal(72, 12), 0, 100))

        # Personality
        if career == 0:
            personality = np.random.choice([0, 1, 2], p=[0.40, 0.25, 0.35])
        elif career == 1:
            personality = np.random.choice([0, 1, 2], p=[0.35, 0.30, 0.35])
        elif career == 2:
            personality = np.random.choice([0, 1, 2], p=[0.15, 0.55, 0.30])
        elif career == 3:
            personality = np.random.choice([0, 1, 2], p=[0.30, 0.35, 0.35])
        else:
            personality = np.random.choice([0, 1, 2], p=[0.20, 0.55, 0.25])

        stress_tolerance = int(np.clip(np.random.normal(3, 1), 1, 5))

        if career == 0:
            strength = np.random.choice([0, 1, 2], p=[0.20, 0.20, 0.60])
        elif career == 1:
            strength = np.random.choice([0, 1, 2], p=[0.15, 0.25, 0.60])
        elif career == 2:
            strength = np.random.choice([0, 1, 2], p=[0.15, 0.55, 0.30])
        elif career == 3:
            strength = np.random.choice([0, 1, 2], p=[0.60, 0.20, 0.20])
        else:
            strength = np.random.choice([0, 1, 2], p=[0.15, 0.65, 0.20])

        # Talent area
        if career == 3:
            talent_area = np.random.choice([0, 1, 2, 3, 4, 5, 6, 7], p=[0.18, 0.15, 0.12, 0.10, 0.15, 0.10, 0.12, 0.08])
        elif career == 4:
            talent_area = np.random.choice([0, 1, 2, 3, 4, 5, 6, 7], p=[0.05, 0.05, 0.05, 0.50, 0.05, 0.05, 0.05, 0.20])
        else:
            talent_area = np.random.choice([0, 1, 2, 3, 4, 5, 6, 7])

        experience = np.random.choice([0, 1, 2])
        consistency = np.random.choice([0, 1, 2, 3])
        training_type = np.random.choice([0, 1], p=[0.45, 0.55])
        performance_level = int(np.clip(np.random.normal(2, 1.5), 0, 5))
        public_exposure = int(np.clip(np.random.normal(3, 1), 1, 5))
        risk_tolerance = int(np.clip(np.random.normal(3, 1), 1, 5))
        family_support = int(np.clip(np.random.normal(3, 1), 1, 5))

        records.append({
            "stream": stream,
            "math_marks": math,
            "physics_marks": physics,
            "chemistry_marks": chemistry,
            "biology_marks": biology,
            "language_marks": language,
            "accountancy_marks": accountancy,
            "business_marks": business,
            "economics_marks": economics,
            "history_marks": history,
            "political_science_marks": political_science,
            "geography_marks": geography,
            "sociology_marks": sociology,
            "psychology_marks": psychology,
            "personality": personality,
            "stress_tolerance": stress_tolerance,
            "strength": strength,
            "talent_area": talent_area,
            "experience": experience,
            "consistency": consistency,
            "training_type": training_type,
            "performance_level": performance_level,
            "public_exposure": public_exposure,
            "risk_tolerance": risk_tolerance,
            "family_support": family_support,
            "career_domain": career
        })

    df = pd.DataFrame(records)
    df.to_csv("career_dataset_v2.csv", index=False)
    print(f"Dataset saved: {len(df)} rows")
    print(df["career_domain"].value_counts())

if __name__ == "__main__":
    generate_dataset()
