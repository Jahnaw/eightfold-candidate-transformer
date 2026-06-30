# Candidate Profile Transformer

A Python-based ETL (Extract–Transform–Load) pipeline that transforms candidate information from multiple data sources into a single canonical candidate profile.

This project was developed as part of the Eightfold AI Software Engineering Assignment.

---

## Features

- Parses structured data from a recruiter CSV file.
- Parses unstructured data from a Resume PDF.
- Extracts candidate information including:
  - Full Name
  - Email(s)
  - Phone Number(s)
  - Skills
  - Education
  - Experience
  - Current Company
  - Headline
  - Location
- Normalizes extracted data:
  - Phone numbers
  - Email addresses
  - Skills
  - Locations
- Merges information from multiple sources using configurable merge policies.
- Tracks provenance (source of each field).
- Assigns confidence scores to merged fields.
- Supports configurable output using `config.json`.
- Validates the final JSON before exporting.

---

## Project Structure

```
eightfold-candidate-transformer/
│
├── src/
│   ├── parser/
│   ├── extractor/
│   ├── normalizer/
│   ├── merger/
│   ├── projection/
│   └── models/
│
├── sample_inputs/
│   ├── recruiter.csv
│   └── resume.pdf
│
├── sample_outputs/
│   └── candidate.json
│
├── main.py
├── config.json
├── requirements.txt
├── README.md
```

---

## Architecture

```
Structured CSV
        │
        ▼
   CSV Parser
        │
        ▼
 CSV Extractor
        │
        ▼
 CandidateRecord
        │
        │
Resume PDF
        │
        ▼
   PDF Parser
        │
        ▼
Resume Extractor
        │
        ▼
 CandidateRecord
        │
        ▼
Normalization Engine
        │
        ▼
 Merge Engine
        │
        ▼
Canonical Candidate
        │
        ▼
Projection Engine
        │
        ▼
Output Validator
        │
        ▼
candidate.json
```

---

## Merge Policy

| Field | Strategy |
|-------|----------|
| candidate_id | CSV First |
| full_name | Resume First |
| emails | Union |
| phones | Union |
| current_company | Resume First |
| headline | CSV First |
| location | Resume First |
| skills | Union |
| education | Resume First |
| experience | Resume First |

---

## Confidence Scores

| Source | Score |
|--------|------|
| Resume | 0.95 |
| CSV | 0.90 |
| Merged | 0.92 |
| Missing | 0.00 |

---

## Provenance

Each merged field records its origin:

- `resume`
- `csv`
- `merged`
- `unknown`

Example:

```json
{
  "provenance": {
    "full_name": "resume",
    "skills": "merged"
  }
}
```

---

## Configuration

The output structure is configurable through `config.json`.

Example:

```json
{
  "fields": [
    {
      "path": "candidate_name",
      "from": "full_name"
    }
  ]
}
```

Changing the configuration changes the generated JSON without modifying the source code.

---

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it.

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

```bash
python main.py --csv sample_inputs/recruiter.csv --resume sample_inputs/resume.pdf
```

The generated output is stored in:

```
sample_outputs/candidate.json
```

---

## Sample Input

### Structured Source

- Recruiter CSV

### Unstructured Source

- Resume PDF

---

## Sample Output

The generated canonical profile contains:

- Candidate Information
- Provenance
- Confidence Scores

and is written to:

```
sample_outputs/candidate.json
```

---

## Technologies Used

- Python
- Pandas
- pdfplumber
- Pydantic
- phonenumbers
- jsonschema
- Typer
- Rich

---

## Future Improvements

- LinkedIn/GitHub profile integration
- Advanced NLP-based resume parsing
- Additional normalization rules
- REST API interface
- Web-based user interface
