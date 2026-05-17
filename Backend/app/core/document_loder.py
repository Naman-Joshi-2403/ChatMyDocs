import fitz
import io
from docx import Document
from langchain.schema import Document as LCDocument


def load_pdf(file_bytes: bytes , file_name: str, session_id: str) -> list[LCDocument]:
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

def load_word(file_bytes: bytes , file_name: str, session_id: str) -> list[LCDocument]:
    docs = []
    doc = Document(io.BytesIO(file_bytes))

    current_text = []
    word_count = 0
    virtual_page = 1

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        current_text.append(text)
        word_count += len(text.split())

        if word_count >= 500:
            docs.append(LCDocument(
                page_content = "\n".join(current_text),
                metadata = {
                    "filename" : file_name,
                    "page_number" : virtual_page,
                    "file_type" : "docx",
                    "session_id" : session_id
                }
            ))

            current_text = []
            word_count = 0
            virtual_page += 1

    if current_text:
        docs.append(LCDocument(
            page_content="\n".join(current_text),
            metadata={
                "filename": file_name,
                "page_number": virtual_page,
                "file_type": "docx",
                "session_id": session_id,
            }
        ))
    return docs

def load_document(file_bytes: bytes , file_name: str, session_id: str) -> list[LCDocument]:
    ext = file_name.lower().split(".")[-1] 
    if ext == "pdf":
        return load_pdf(file_bytes=file_bytes, file_name=file_name, session_id=session_id)
    elif ext == "docx":
        return load_word(file_bytes=file_bytes, file_name=file_name, session_id=session_id)
    else:
        raise ValueError(f"Unsupported file type: .{ext} — only PDF and DOCX are accepted.")

