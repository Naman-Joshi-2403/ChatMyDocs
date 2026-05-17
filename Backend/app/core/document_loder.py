import fitz
from docx import Document
from langchain.schema import Document as LCDocument


def load_pdf(file_bytes: bytes , file_name: str, session_id: str):
    docs = []
    pdf = fitz.open(stream=file_bytes, filetype="pdf")

    for page_num in range(len(pdf)):
        page = pdf[page_num]
        text = page.get_text().strip()

        if not text:
            continue

        docs.append(LCDocument(
            page_context = text,
            metadata={
                "filename" : file_name,
                "page_number" : page_num + 1,
                "file_type" : "pdf",
                "session_id" : session_id
             }
        ))

        pdf.close()
        return docs
