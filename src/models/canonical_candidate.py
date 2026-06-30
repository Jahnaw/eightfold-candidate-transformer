from pydantic import BaseModel, Field
from typing import Dict, List, Optional


class CandidateData(BaseModel):

    candidate_id: Optional[str] = None

    full_name: Optional[str] = None

    emails: List[str] = Field(default_factory=list)

    phones: List[str] = Field(default_factory=list)

    current_company: Optional[str] = None

    headline: Optional[str] = None

    location: Optional[str] = None

    skills: List[str] = Field(default_factory=list)

    education: List[str] = Field(default_factory=list)

    experience: List[str] = Field(default_factory=list)


class CanonicalCandidate(BaseModel):

    candidate: CandidateData

    provenance: Dict[str, str] = Field(default_factory=dict)

    confidence: Dict[str, float] = Field(default_factory=dict)