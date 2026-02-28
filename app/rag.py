import os
import tempfile
from typing import List, Optional
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable

class RAGPipeline:
    """
    A Retrieval-Augmented Generation (RAG) pipeline for answering questions based on PDF documents.
    """

    def __init__(self, persist_directory: str = "chroma_db"):
        self.persist_directory = persist_directory
        self.embeddings = OpenAIEmbeddings()
        self.llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
        self.vector_store: Optional[Chroma] = None
        self.chain: Optional[Runnable] = None

    def initialize_chain(self) -> None:
        """
        Initializes the Retrieval Chain using the pre-loaded vector store.
        """
        if not self.vector_store:
            raise ValueError("Vector store is not initialized. Please load documents first.")
        
        retriever = self.vector_store.as_retriever(search_kwargs={"k": 3})
        
        system_prompt = (
            "Du er en intelligent og hjelpsom assistent for saksbehandling og logistikk."
            "Bruk følgende biter av uthentet kontekst for å svare på spørsmålet."
            "Hvis du ikke vet svaret, bare si at du ikke vet det."
            "Hold svaret kortfattet og presist."
            "\n\n"
            "{context}"
        )
        
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", "{input}"),
            ]
        )
        
        question_answer_chain = create_stuff_documents_chain(self.llm, prompt)
        self.chain = create_retrieval_chain(retriever, question_answer_chain)

    def process_and_load_pdfs(self, pdf_files_bytes: List[bytes], file_names: List[str]) -> None:
        """
        Takes raw PDF bytes, loads them, chunks them, and stores them in ChromaDB.
        """
        all_splits = []
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

        # Process each uploaded file
        for idx, pdf_bytes in enumerate(pdf_files_bytes):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                tmp_file.write(pdf_bytes)
                tmp_file_path = tmp_file.name

            try:
                loader = PyPDFLoader(tmp_file_path)
                docs = loader.load()
                splits = text_splitter.split_documents(docs)
                for split in splits:
                    split.metadata["source"] = file_names[idx]
                all_splits.extend(splits)
            finally:
                os.remove(tmp_file_path)

        # Store in ChromaDB
        self.vector_store = Chroma.from_documents(
            documents=all_splits,
            embedding=self.embeddings,
            persist_directory=self.persist_directory,
        )
        self.vector_store.persist()
        
        # After updating the vector store, initialize the chain
        self.initialize_chain()

    def query(self, question: str) -> dict:
        """
        Queries the RAG pipeline with a user question.
        Returns a dictionary with 'answer' and 'context'.
        """
        if not self.chain:
            raise ValueError("The pipeline chain is not initialized. Load documents first.")
        
        return self.chain.invoke({"input": question})
