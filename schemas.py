"""
Pydantic schemas for request/response validation.
All encoding values strictly match the dataset specification.
"""

from pydantic import BaseModel, field_validator, model_validator
from typing import Literal


class StudentInput(BaseModel):
    # Stream: 0=Science, 1=Commerce, 2=Arts
    stream: Literal[0, 1, 2]

    # Academic Marks (0–100)
    math_marks: int = 0
    physics_marks: int = 0
    chemistry_marks: int = 0
    biology_marks: int = 0
    language_marks: int = 0
    accountancy_marks: int = 0
    business_marks: int = 0
    economics_marks: int = 0
    history_marks: int = 0
    political_science_marks: int = 0
    geography_marks: int = 0
    sociology_marks: int = 0
    psychology_marks: int = 0

    # Personality: 0=Introvert, 1=Extrovert, 2=Ambivert
    personality: Literal[0, 1, 2]

    # Stress tolerance: 1–5
    stress_tolerance: int

    # Strength: 0=Creative, 1=Leadership, 2=Logical
    strength: Literal[0, 1, 2]

    # Passion Features
    # Talent area: 0=Dance,1=Singing,2=Instrument Playing,3=Sports,4=Drawing,5=Sculpting,6=Painting,7=Other
    talent_area: Literal[0, 1, 2, 3, 4, 5, 6, 7]

    # Experience: 0=1-2yrs, 1=3-5yrs, 2=6+yrs
    experience: Literal[0, 1, 2]

    # Consistency: 0=Yearly, 1=Monthly, 2=Weekly, 3=Daily
    consistency: Literal[0, 1, 2, 3]

    # Training type: 0=Self Learning, 1=Professional Training
    training_type: Literal[0, 1]

    # Performance level: 0=None,1=School,2=District,3=State,4=National,5=International
    performance_level: Literal[0, 1, 2, 3, 4, 5]

    # Public exposure: 1–5
    public_exposure: int

    # Risk tolerance: 1–5
    risk_tolerance: int

    # Family support: 1–5
    family_support: int

    @field_validator("stress_tolerance", "public_exposure", "risk_tolerance", "family_support")
    @classmethod
    def validate_1_to_5(cls, v: int) -> int:
        if not (1 <= v <= 5):
            raise ValueError(f"Value must be between 1 and 5, got {v}")
        return v

    @field_validator(
        "math_marks", "physics_marks", "chemistry_marks", "biology_marks",
        "language_marks", "accountancy_marks", "business_marks", "economics_marks",
        "history_marks", "political_science_marks", "geography_marks",
        "sociology_marks", "psychology_marks"
    )
    @classmethod
    def validate_marks(cls, v: int) -> int:
        if not (0 <= v <= 100):
            raise ValueError(f"Marks must be between 0 and 100, got {v}")
        return v

    @model_validator(mode="after")
    def zero_out_irrelevant_subjects(self) -> "StudentInput":
        """Ensure non-relevant subjects are zeroed based on stream."""
        if self.stream == 0:  # Science
            self.accountancy_marks = 0
            self.business_marks = 0
            self.economics_marks = 0
            self.history_marks = 0
            self.political_science_marks = 0
            self.geography_marks = 0
            self.sociology_marks = 0
            self.psychology_marks = 0
        elif self.stream == 1:  # Commerce
            self.physics_marks = 0
            self.chemistry_marks = 0
            self.biology_marks = 0
            self.history_marks = 0
            self.political_science_marks = 0
            self.geography_marks = 0
            self.sociology_marks = 0
            self.psychology_marks = 0
        elif self.stream == 2:  # Arts
            self.physics_marks = 0
            self.chemistry_marks = 0
            self.biology_marks = 0
            self.accountancy_marks = 0
            self.business_marks = 0
            self.economics_marks = 0
            self.math_marks = 0
        return self


class PredictionResponse(BaseModel):
    predicted_domain: str
    domain_code: int
    confidence: float
    job_roles: list[str] = []
