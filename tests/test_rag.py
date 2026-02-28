import pytest
from unittest.mock import MagicMock, patch
from app.rag import RAGPipeline

@pytest.fixture
def mock_open_ai():
    with patch("app.rag.OpenAIEmbeddings"), \
         patch("app.rag.ChatOpenAI"):
        yield

def test_rag_pipeline_initialization(mock_open_ai):
    """Test standard initialization."""
    pipeline = RAGPipeline(persist_directory="mock_db")
    assert pipeline.persist_directory == "mock_db"
    assert pipeline.vector_store is None
    assert pipeline.chain is None

def test_rag_query_before_initialization(mock_open_ai):
    """Test that querying without documents throws an error."""
    pipeline = RAGPipeline()
    with pytest.raises(ValueError, match="The pipeline chain is not initialized. Load documents first."):
        pipeline.query("Hva er reglene for pakkelevering?")

@patch("app.rag.Chroma")
@patch("app.rag.PyPDFLoader")
def test_rag_process_docs_mocked(mock_loader, mock_chroma, mock_open_ai):
    """Test document loading and embedding."""
    # Setup mocks
    mock_instance = MagicMock()
    mock_chroma.from_documents.return_value = mock_instance
    
    loader_instance = MagicMock()
    loader_instance.load.return_value = [MagicMock(page_content="Test document", metadata={})]
    mock_loader.return_value = loader_instance
    
    # Run test
    pipeline = RAGPipeline("mock_db")
    
    # Mock initialize chain since it depends on Langchain building complex runnables
    with patch.object(pipeline, 'initialize_chain') as mock_init:
        # Mock byte objects representing fake PDF files.
        pipeline.process_and_load_pdfs([b"PDF-content"], ["test.pdf"])
        
        # Verify chroma was called to create vector store
        mock_chroma.from_documents.assert_called_once()
        assert pipeline.vector_store == mock_instance
        # Verify initialization was called inside process_and_load_pdfs
        mock_init.assert_called_once()
