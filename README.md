# Intelligent Product Portfolio Assistant

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-v0.1-green?style=flat)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-412991?style=flat&logo=openai&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat&logo=streamlit&logoColor=white)

An **AI-powered Virtual Assistant** designed to streamline access to product portfolios. This tool ingests product documentation (PDFs, Text) and uses **Retrieval-Augmented Generation (RAG)** to answer queries and perform actions like drafting client emails.

---

## 🚀 Features

-   **📄 Smart Document Ingestion**: parses and indexes PDF and Text product manuals using ChromaDB.
-   **🤖 RAG Indexing**: efficiently retrieves relevant context to answer specific product questions.
-   **✉️ Action-Oriented**: Includes a custom tool to draft professional emails based on retrieved data.
-   **🖥️ Interactive UI**: Built with Streamlit for a clean, user-friendly experience.

## 🛠️ Tech Stack

-   **Core**: Python
-   **Orchestration**: LangChain (Agents & Chains)
-   **Vector Store**: ChromaDB
-   **LLM**: OpenAI GPT-3.5-turbo (Configurable)
-   **UI**: Streamlit

## 📂 Project Structure

```
├── data/               # Stores uploaded documents and vector DB
├── src/                # Source code
│   ├── app.py          # Streamlit entry point
│   ├── assistant.py    # RAG Agent and Tools logic
│   ├── vector_store.py # Data ingestion and embedding
│   └── config.py       # Configuration settings
├── tests/              # Test scripts
├── .env.example        # API Key template
└── requirements.txt    # Project dependencies
```

## ⚡ Getting Started

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/product-portfolio-assistant.git
    cd product-portfolio-assistant
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Setup Configuration**:
    - Rename `.env.example` to `.env`.
    - Add your OpenAI API Key: `OPENAI_API_KEY=sk-...`

4.  **Run the App**:
    ```bash
    streamlit run src/app.py
    ```

## 🧪 Testing

Run the automated RAG verification script:

```bash
python tests/test_rag.py
```

## 📈 Future Improvements

-   Add support for more file formats (DOCX, CSV).
-   Integrate Outlook/Gmail API for sending emails directly.
-   Implement open-source LLMs (Llama 3, Mistral) for local inference.

---

*Created by [Your Name] for the Product Portfolio Assistant Project.*
