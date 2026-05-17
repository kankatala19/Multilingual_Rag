from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .vectordb import store_document
from .embeddings import get_embedding
import uuid

def load_pdf(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text

def chunk_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=20
    )

    chunks = splitter.split_text(text)

    return chunks

def ingest(file_path):
    text = load_pdf(file_path)

    chunks = chunk_text(text)

    for chunk in chunks:
        embedding = get_embedding(chunk)

        store_document(
            doc_id=str(uuid.uuid4()),
            text=chunk,
            embedding=embedding
        )

    print("Ingestion Complete")