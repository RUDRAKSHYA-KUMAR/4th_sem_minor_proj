"""
Utility helpers for the Career Prediction backend.
"""

from schemas import StudentInput

FEATURE_ORDER = [
    "stream", "math_marks", "physics_marks", "chemistry_marks", "biology_marks",
    "language_marks", "accountancy_marks", "business_marks", "economics_marks",
    "history_marks", "political_science_marks", "geography_marks",
    "sociology_marks", "psychology_marks", "personality", "stress_tolerance",
    "strength", "talent_area", "experience", "consistency", "training_type",
    "performance_level", "public_exposure", "risk_tolerance", "family_support"
]


def student_input_to_dict(student: StudentInput) -> dict:
    """
    Convert validated StudentInput to a plain dict ordered by FEATURE_ORDER.
    Non-relevant subject marks are already zeroed by the Pydantic validator.
    """
    data = student.model_dump()
    return {k: data[k] for k in FEATURE_ORDER}


def format_confidence(confidence: float) -> str:
    """Format confidence as percentage string."""
    return f"{confidence:.1f}%"
