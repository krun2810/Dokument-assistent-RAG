# 📄 AI Dokument-assistent (RAG)

En Retrieval-Augmented Generation (RAG) chatbot bygget i Python som lar deg laste opp PDF-dokumenter – som lovverk fra Nav eller fraktvilkår fra Posten – og stille spørsmål til innholdet basert på generativ AI.

Dette prosjektet er laget med fokus på **moderne AI-bruk (LLMs/RAG)**, **god kodekvalitet**, og **DevOps-prinsipper** (CI/CD pipeline, Docker, og test-drevet utvikling).

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31-red?logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.1.6-green?logo=chainlink&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Supported-blue?logo=docker)

## ✨ Funksjonalitet
- **Dokumentopplasting:** Last opp flere PDF-er samtidig.
- **Vektordatabase:** Bruker ChromaDB for rask og effektiv lagring av dokument-embeddings i minnet/lokalt.
- **Språkmodell:** Pekt mot OpenAI sine modeller, sydd sammen med Langchain for presise spørsmålssvar (RAG-Mønsteret).
- **Frontend Chat UI:** Et stilrent design ved hjelp av Streamlit. 
- **Type Hinting & Formatering:** Skrevet med Type Hints i Python og formatert automatisk (Black & Ruff) for å fange opp feil tidlig.

## 🛠️ Teknologistakk
- **Backend & AI:** Python, LangChain, ChromaDB, OpenAI API, PyPDF
- **Frontend:** Streamlit
- **DevOps & Testing:** Docker, GitHub Actions (CI), Pytest
- **Kvalitetsikring:** Black (formatering), Ruff (linting)

## 🚀 Kom i gang
Du kan kjøre dette prosjektet enten direkte på maskinen din eller gjennom Docker.
Sørg for å ha en [OpenAI API Nøkkel](https://platform.openai.com/api-keys) klar.

### Alternativ 1: Kjøre lokalt med Python
1. Klon prosjektet og gå til mappen.
2. Sett opp et virtuelt miljø og installer pakker:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
3. Kjør Streamlit applikasjonen:
```bash
streamlit run app/main.py
```
*(Eventuelt kan du legge inn API-nøkkelen i `app/main.py`-UIet når appen kjører).*

### Alternativ 2: Kjøre med Docker
1. Bygg imaget:
```bash
docker build -t dokument-assistent-rag .
```
2. Kjør imaget:
```bash
docker run -p 8501:8501 dokument-assistent-rag
```
3. Åpne `http://localhost:8501` i nettleseren din.

## 🧪 Testing og CI/CD
Koden er satt opp med enhets-tester via **Pytest**.
For å kjøre testene lokalt:
```bash
pytest tests/
```
Prosjektet har også en **GitHub Actions Pipeline** `.github/workflows/ci.yml` som automatisk kjører tester, formatering (`black`) og linting (`ruff`) hver gang kode pushes til `main`.

## 📈 Hvorfor dette prosjektet?
Dette prosjektet er et teknisk utstillingsvindu tilpasset moderne behov i selskaper som **Nav** og **Posten Bring**, og demonstrerer:
* **AI & Dataprodukter:** Praktisk bruk av store språkmodeller for å skape forretningsverdi av ustrukturert data (Dokumenter).
* **Systemutvikling & Ryddighet:** Strukturert kode og gode "Clean Code"-praksiser.
* **Versjonskontroll og Automasjon:** GitHub CI/CD, sikre og reproduserbare miljøer (Docker).
