
from pypdf import PdfReader

MAX_CHARS = 50000  # Stop reading once we have enough text

def extract_text_from_pdf(pdf_file, max_chars=MAX_CHARS):

    reader = PdfReader(pdf_file)

    extracted_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            extracted_text += text + "\n"

        # Early stop — no need to read more pages than we'll use
        if len(extracted_text) >= max_chars:
            break

    return extracted_text
