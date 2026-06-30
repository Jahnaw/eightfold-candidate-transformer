import pdfplumber
from pathlib import Path


class PDFParser:
    """
    Reads a resume PDF and extracts all text.
    """

    def __init__(self, pdf_path: str):
        self.pdf_path = Path(pdf_path)

    def parse(self):
        """
        Returns the entire text content of the PDF.
        """

        if not self.pdf_path.exists():
            raise FileNotFoundError(
                f"Resume PDF not found: {self.pdf_path}"
            )

        extracted_text = ""

        with pdfplumber.open(self.pdf_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()

                if text:
                    extracted_text += text + "\n"

        return extracted_text