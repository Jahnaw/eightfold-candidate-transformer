from src.models.candidate import CandidateRecord
from src.models.canonical_candidate import (
    CanonicalCandidate,
    CandidateData,
)

from src.merger.policy import MERGE_POLICY
from src.merger.strategies import MergeStrategies


class MergeEngine:

    STRATEGIES = {
        "resume_first": MergeStrategies.resume_first,
        "csv_first": MergeStrategies.csv_first,
        "union": MergeStrategies.union,
    }

    def merge(
        self,
        csv_candidate: CandidateRecord,
        resume_candidate: CandidateRecord,
    ):

        merged = CandidateData()

        provenance = {}
        confidence = {}

        for field, strategy_name in MERGE_POLICY.items():

            strategy = self.STRATEGIES[strategy_name]

            csv_value = getattr(csv_candidate, field)
            resume_value = getattr(resume_candidate, field)

            value = strategy(csv_value, resume_value)

            setattr(merged, field, value)

            # ----------------------------
            # Provenance
            # ----------------------------

            if strategy_name == "resume_first":

                if resume_value:
                    provenance[field] = "resume"
                    confidence[field] = 0.95
                elif csv_value:
                    provenance[field] = "csv"
                    confidence[field] = 0.90
                else:
                    provenance[field] = "unknown"
                    confidence[field] = 0.0

            elif strategy_name == "csv_first":

                if csv_value:
                    provenance[field] = "csv"
                    confidence[field] = 0.90
                elif resume_value:
                    provenance[field] = "resume"
                    confidence[field] = 0.95
                else:
                    provenance[field] = "unknown"
                    confidence[field] = 0.0

            elif strategy_name == "union":

                if csv_value and resume_value:
                    provenance[field] = "merged"
                    confidence[field] = 0.92
                elif csv_value:
                    provenance[field] = "csv"
                    confidence[field] = 0.90
                elif resume_value:
                    provenance[field] = "resume"
                    confidence[field] = 0.95
                else:
                    provenance[field] = "unknown"
                    confidence[field] = 0.0

        return CanonicalCandidate(
            candidate=merged,
            provenance=provenance,
            confidence=confidence,
        )