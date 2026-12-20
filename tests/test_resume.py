import io
from pypdf import PdfWriter
from services.resume_service import extract_text, ResumeValidationError


class Upload:
    name = "resume.pdf"

    def __init__(self, data):
        self.data = data

    def getvalue(self):
        return self.data


def test_invalid_pdf_extension():
    upload = Upload(b"%PDF")
    upload.name = "resume.txt"
    try:
        extract_text(upload)
        assert False, "Expected ResumeValidationError"
    except ResumeValidationError:
        assert True


def test_empty_resume():
    try:
        extract_text(Upload(b""))
        assert False, "Expected ResumeValidationError"
    except ResumeValidationError:
        assert True
