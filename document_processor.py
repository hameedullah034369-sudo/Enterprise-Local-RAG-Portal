import pdfplumber
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
import os

class DocumentProcessor:
    def __init__(self):
        # Lightweight local embedding model for vector conversion
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vector_db = None

    def extract_text_from_pdf(self, pdf_file) -> str:
        """Extracts clean text from uploaded PDF using pdfplumber."""
        extracted_text = ""
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    extracted_text += text + "\n"
        return extracted_text.strip()

    def process_and_vectorize(self, text: str):
        """Splits large text into chunks and stores vectors in ChromaDB."""
        # Split 150k+ character PDFs into 1,000-character overlapping chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks = text_splitter.split_text(text)
        
        # Build in-memory vector store
        self.vector_db = Chroma.from_texts(
            texts=chunks,
            embedding=self.embeddings
        )
        return len(chunks)

    def search_relevant_chunks(self, query: str, top_k: int = 3) -> str:
        """Finds the most relevant document passages for a user query."""
        if not self.vector_db:
            return ""
        
        docs = self.vector_db.similarity_search(query, k=top_k)
        context = "\n\n---\n\n".join([doc.page_content for doc in docs])
        return context