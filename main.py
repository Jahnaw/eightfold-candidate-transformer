import json
import typer
from rich import print

from src.parser.csv_parser import CSVParser
from src.parser.pdf_parser import PDFParser

from src.extractor.csv_extractor import CSVExtractor
from src.extractor.resume_extractor import ResumeExtractor

from src.normalizer.candidate_normalizer import CandidateNormalizer

from src.merger.merge import MergeEngine
from src.projection.projector import Projector
from src.projection.validator import Validator

app = typer.Typer()


@app.command()
def run(
    csv: str = typer.Option(...),
    resume: str = typer.Option(...),
    config: str = typer.Option("config.json"),
):

    # Parse
    csv_records = CSVParser(csv).parse()
    resume_text = PDFParser(resume).parse()

    # Extract
    csv_candidate = CSVExtractor().extract(csv_records[0])
    resume_candidate = ResumeExtractor().extract(resume_text)

    # Normalize
    normalizer = CandidateNormalizer()

    csv_candidate = normalizer.normalize(csv_candidate)
    resume_candidate = normalizer.normalize(resume_candidate)

    # Merge
    merge_engine = MergeEngine()

    canonical_candidate = merge_engine.merge(
        csv_candidate,
        resume_candidate,
    )

    # Project
    projector = Projector()

    output = projector.project(
        canonical_candidate,
        config,
    )

    validator = Validator()

    validator.validate(output)

    # Save JSON
    with open(
        "sample_outputs/candidate.json",
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            output,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print("\n[bold green]Candidate profile generated successfully![/bold green]\n")

    print(output)


if __name__ == "__main__":
    app()