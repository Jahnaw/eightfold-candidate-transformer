from src.models.candidate import CandidateRecord


class CSVExtractor:

    def extract(self, record: dict) -> CandidateRecord:

        return CandidateRecord(

            candidate_id=str(record.get("candidate_id", "")),

            full_name=record.get("full_name"),

            emails=[record["email"]] if record.get("email") else [],

            phones=[str(record["phone"])] if record.get("phone") else [],

            current_company=record.get("current_company"),

            headline=record.get("title"),
        )