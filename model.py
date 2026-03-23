"""
ML Model loader and predictor.
Loads the pre-trained RandomForestClassifier and exposes prediction logic.
"""

import os
import joblib
import numpy as np
from pathlib import Path

# Career domain label mapping
CAREER_LABELS = {
    0: "Technology",
    1: "Medical",
    2: "Commerce",
    3: "Arts",
    4: "Defence"
}

# ── Job Role Definitions ──────────────────────────────────────────────────────
# Keyed by (domain_code, strength): 0=Creative, 1=Leadership, 2=Logical
# talent_area used for fine-tuning within Arts & Technology
JOB_ROLE_MAP = {
    # ── Technology (0) ────────────────────────────────────────────────────────
    (0, 2): ["Backend Developer", "Data Scientist", "DevOps Engineer", "ML Engineer", "Database Administrator"],
    (0, 0): ["Frontend Developer", "UI/UX Designer", "Game Developer", "Creative Technologist", "Motion Graphics Developer"],
    (0, 1): ["Engineering Manager", "Product Manager", "Tech Lead", "CTO", "Scrum Master"],

    # ── Medical (1) ────────────────────────────────────────────────────────────
    (1, 2): ["Research Scientist", "Pathologist", "Clinical Data Analyst", "Pharmacologist", "Biomedical Engineer"],
    (1, 0): ["Occupational Therapist", "Physiotherapist", "Medical Illustrator", "Art Therapist"],
    (1, 1): ["Hospital Administrator", "Medical Director", "Public Health Officer", "Healthcare Consultant"],

    # ── Commerce (2) ──────────────────────────────────────────────────────────
    (2, 2): ["Financial Analyst", "Actuary", "Investment Banker", "Chartered Accountant", "Data Analyst"],
    (2, 0): ["Marketing Creative", "Brand Strategist", "Content Marketer", "Advertising Designer"],
    (2, 1): ["Business Manager", "Entrepreneur", "HR Manager", "Sales Director", "Operations Manager"],

    # ── Arts (3) ──────────────────────────────────────────────────────────────
    (3, 0): ["Graphic Designer", "Illustrator", "Film Director", "Animator", "Fashion Designer"],
    (3, 2): ["Art Curator", "Journalist", "Copywriter", "Researcher", "Music Producer"],
    (3, 1): ["Theatre Director", "Film Producer", "Creative Director", "Art Gallery Manager"],

    # ── Defence (4) ────────────────────────────────────────────────────────────
    (4, 1): ["Military Officer", "IPS Officer", "NDA Cadet", "Police Officer", "Paramilitary Officer"],
    (4, 2): ["Intelligence Analyst", "Cyber Security Analyst", "Defence Researcher", "Forensic Specialist"],
    (4, 0): ["Military Correspondent", "War Photographer", "Defence PR Officer"],
}

# Talent-area fine-tuning for Technology (domain 0)
TECH_TALENT_OVERRIDES = {
    0: ["Game Developer", "Interactive Media Designer", "VR/AR Developer"],      # Dance → interactive
    1: ["Audio Engineer", "Music Tech Developer", "Podcast Platform Dev"],        # Singing
    2: ["Audio Software Developer", "DSP Engineer", "Music App Developer"],       # Instrument
    3: ["Sports Tech Analyst", "Wearables Developer", "Performance Data Scientist"], # Sports
    4: ["UI/UX Designer", "Frontend Developer", "Creative Technologist"],         # Drawing
    5: ["3D Modeller", "CAD Engineer", "Product Designer"],                       # Sculpting
    6: ["Digital Artist", "Creative Coder", "NFT/Digital Media Developer"],       # Painting
    # 7 (Other) → use default map
}

# Talent-area fine-tuning for Arts (domain 3)
ARTS_TALENT_OVERRIDES = {
    0: ["Choreographer", "Dance Teacher", "Performing Arts Manager"],
    1: ["Singer", "Music Composer", "Vocal Coach", "Music Director"],
    2: ["Musician", "Music Composer", "Orchestra Conductor", "Music Producer"],
    3: ["Sports Journalist", "Sports Commentator", "Sports Photographer"],
    4: ["Illustrator", "Graphic Novelist", "Concept Artist"],
    5: ["Sculptor", "Ceramics Artist", "Installation Artist"],
    6: ["Painter", "Muralist", "Gallery Artist", "Art Director"],
}


def get_job_roles(domain_code: int, input_data: dict) -> list:
    """
    Return 3–5 job role suggestions based on domain + strength + talent_area.

    Args:
        domain_code: Predicted career domain (0–4).
        input_data:  Full feature dict from the student input.

    Returns:
        List of job role strings.
    """
    strength     = int(input_data.get("strength", 2))     # 0=Creative,1=Leadership,2=Logical
    talent_area  = int(input_data.get("talent_area", 7))  # 0–7

    # Check talent-area overrides first (only for Tech & Arts)
    if domain_code == 0 and talent_area in TECH_TALENT_OVERRIDES:
        return TECH_TALENT_OVERRIDES[talent_area]

    if domain_code == 3 and talent_area in ARTS_TALENT_OVERRIDES:
        return ARTS_TALENT_OVERRIDES[talent_area]

    # Fall back to domain + strength map
    roles = JOB_ROLE_MAP.get((domain_code, strength))

    # If no exact match, try Logical as sensible default
    if not roles:
        roles = JOB_ROLE_MAP.get((domain_code, 2), ["Career Counsellor"])

    return roles

# Feature order MUST match training feature order
FEATURE_ORDER = [
    "stream", "math_marks", "physics_marks", "chemistry_marks", "biology_marks",
    "language_marks", "accountancy_marks", "business_marks", "economics_marks",
    "history_marks", "political_science_marks", "geography_marks",
    "sociology_marks", "psychology_marks", "personality", "stress_tolerance",
    "strength", "talent_area", "experience", "consistency", "training_type",
    "performance_level", "public_exposure", "risk_tolerance", "family_support"
]

MODEL_PATH = Path(__file__).parent / "model.pkl"

_model = None


def get_model():
    """Load model lazily (singleton pattern)."""
    global _model
    if _model is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model file not found at {MODEL_PATH}. "
                "Please run the training script first."
            )
        _model = joblib.load(MODEL_PATH)
    return _model


def predict(input_data: dict) -> dict:
    """
    Run prediction on validated input data.

    Args:
        input_data: Dict with all feature values (already validated & zeroed).

    Returns:
        Dict with predicted_domain (str), domain_code (int), confidence (float).
    """
    model = get_model()

    # Build feature vector in exact training order
    feature_vector = np.array([[input_data[f] for f in FEATURE_ORDER]])

    # Predict class and probability
    pred_class = int(model.predict(feature_vector)[0])
    pred_proba = model.predict_proba(feature_vector)[0]
    confidence = float(np.max(pred_proba))

    job_roles = get_job_roles(pred_class, input_data)

    return {
        "predicted_domain": CAREER_LABELS[pred_class],
        "domain_code": pred_class,
        "confidence": round(confidence * 100, 2),
        "job_roles": job_roles,
    }
