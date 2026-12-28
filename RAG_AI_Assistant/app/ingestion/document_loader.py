
from pathlib import Path
import fitz
from docx import Document


def load_document(file_path: str) -> list[dict]:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = path.suffix.lower()
    documents = []

    if extension == ".pdf":
        pdf = fitz.open(path)

        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text().strip()

            if text:
                documents.append({
                    "text": text,
                    "source": path.name,
                    "page": page_number
                })

        pdf.close()

    elif extension == ".docx":
        doc = Document(path)
        text = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
            if paragraph.text.strip()
        )

        if text:
            documents.append({
                "text": text,
                "source": path.name,
                "page": None
            })

    elif extension == ".txt":
        text = path.read_text(encoding="utf-8").strip()

        if text:
            documents.append({
                "text": text,
                "source": path.name,
                "page": None
            })

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    if not documents:
        raise ValueError("No readable text found in document.")

    return documents
