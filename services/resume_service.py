from io import BytesIO
from pypdf import PdfReader


class ResumeValidationError(ValueError):
    pass


def extract_text(uploaded_file, max_mb: int = 5) -> str:
    name = (getattr(uploaded_file, "name", "") or "").lower()
    data = uploaded_file.getvalue() if hasattr(uploaded_file, "getvalue") else uploaded_file.read()
    if not name.endswith(".pdf"):
        raise ResumeValidationError("Only PDF resumes are accepted.")
    if not data:
        raise ResumeValidationError("The uploaded PDF is empty.")
    if len(data) > max_mb * 1024 * 1024:
        raise ResumeValidationError(f"The resume exceeds the {max_mb} MB limit.")
    if not data.startswith(b"%PDF"):
        raise ResumeValidationError("The file does not contain valid PDF data.")
    try:
        reader = PdfReader(BytesIO(data))
        if reader.is_encrypted:
            raise ResumeValidationError("Encrypted PDFs are not supported.")
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    except ResumeValidationError:
        raise
    except Exception as exc:
        raise ResumeValidationError("The PDF could not be read. Please upload another PDF.") from exc
    text = text.strip()
    if not text:
        raise ResumeValidationError("No extractable text was found. A text-based PDF is required; scanned PDFs/OCR are not supported.")
    return text

