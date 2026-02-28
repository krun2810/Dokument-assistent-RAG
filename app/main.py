import streamlit as st
import os
from app.rag import RAGPipeline

st.set_page_config(page_title="RAG Dokument-assistent", page_icon="📄")

def main():
    st.title("📄 AI Dokument-assistent for Saksbehandling og Logistikk")
    
    st.markdown(
        """
        Velkommen! Dette er en RAG-basert (Retrieval-Augmented Generation) assistent som lar deg stille spørsmål 
        til opplastede PDF-dokumenter – enten det gjelder fraktvilkår (Posten) eller lovverk (Nav).
        
        Last opp ett eller flere PDF-dokumenter i sidepanelet for å starte.
        """
    )
    
    # Initialize session state for RAG pipeline if not present
    if "rag" not in st.session_state:
        st.session_state.rag = RAGPipeline()
        
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Sidebar for uploading PDFs
    with st.sidebar:
        st.header("1. Konfigurasjon")
        api_key = st.text_input("OpenAI API Key", type="password", key="password")
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
            
        st.header("2. Last opp Dokumenter")
        uploaded_files = st.file_uploader("Velg PDF-filer", type="pdf", accept_multiple_files=True)
        
        if st.button("Prosessér dokumenter", type="primary"):
            if not api_key:
                st.error("Vennligst oppgi en OpenAI API nøkkel!")
            elif not uploaded_files:
                st.warning("Vennligst last opp minst én PDF!")
            else:
                with st.spinner("Analyserer dokumentene..."):
                    pdf_bytes_list = []
                    file_names = []
                    for uploaded_file in uploaded_files:
                        pdf_bytes_list.append(uploaded_file.getvalue())
                        file_names.append(uploaded_file.name)
                        
                    st.session_state.rag.process_and_load_pdfs(pdf_bytes_list, file_names)
                    st.success("Dokumenter prosessert!")

    # Chat interface
    st.header("3. Chat med Dokumentene dine")
    
    # Display chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    # Input field
    if prompt := st.chat_input("Hva lurer du på? (eks. Hva er fristen for å klage?)"):
        if "OPENAI_API_KEY" not in os.environ or not os.environ["OPENAI_API_KEY"]:
            st.error("Legg til API-nøkkel i sidepanelet først.")
            return
            
        if st.session_state.rag.chain is None:
            st.error("Prosessér dokumentene først!")
            return

        # Add user message to history
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate and add assistant response
        with st.chat_message("assistant"):
            with st.spinner("Søker i dokumentene og tenker..."):
                try:
                    response = st.session_state.rag.query(prompt)
                    st.markdown(response["answer"])
                    st.session_state.messages.append({"role": "assistant", "content": response["answer"]})
                except Exception as e:
                    st.error(f"En feil oppstod: {str(e)}")

if __name__ == "__main__":
    main()
