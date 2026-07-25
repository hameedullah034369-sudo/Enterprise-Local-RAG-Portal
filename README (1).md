
# Project Title :🧠 Enterprise Local RAG Intelligence Portal

## 📌 Description

An enterprise-grade **Retrieval-Augmented Generation (RAG)** application that enables secure, 100% offline querying of large PDF documents. By combining local vector embeddings with **Llama 3.2** via **Ollama**, it delivers fast, accurate, and hallucination-free answers backed by verifiable PDF source citations.

### 🎯 Target Audience

* **Privacy-Conscious Organizations & Enterprises:** Teams handling sensitive, proprietary, or confidential documents that cannot be uploaded to external cloud LLM APIs.
* **Researchers & Data Analysts:** Professionals needing to extract precise insights, section references, and summaries from lengthy technical papers or reports.
* **AI & Software Engineers:** Developers looking for a production-ready reference architecture for local vector search, document indexing, and modular Streamlit UI implementation.


## Acknowledgements

* **[Arch Technologies](https://www.linkedin.com/company/arch-technologies/)** — For providing the technical mentorship, infrastructure, and practical platform to build and deploy enterprise-grade Generative AI workflows.
* **[Ollama](https://ollama.com/)** — For making high-performance Large Language Models accessible and executable locally.
* **[LangChain](https://www.langchain.com/) & [ChromaDB](https://www.trychroma.com/)** — For providing the core orchestration and vector indexing framework for seamless RAG pipelines.
* **[Streamlit](https://streamlit.io/)** — For enabling rapid, elegant UI development for machine learning applications.
* **Open Source Community** — For maintaining the robust Python ecosystem that makes local AI development possible.
## API Reference

```markdown
## 🔌 API Reference

### Document Vectorization & Ingestion

#### `DocumentProcessor.process_and_vectorize(raw_text)`

Chunks raw document text into smaller passages and creates embeddings inside the local vector store.

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `raw_text` | `string` | **Required**. Raw extracted text from the uploaded PDF document. |

**Returns:** `int` — Total number of indexed vector chunks stored in ChromaDB.

---

#### `DocumentProcessor.search_relevant_chunks(query, top_k)`

Executes a semantic vector similarity search against the stored document embeddings.

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `query` | `string` | **Required**. The question or prompt entered by the user. |
| `top_k` | `int` | *Optional*. Number of top matching chunks to retrieve (Default: `3`). |

**Returns:** `string` — Combined document passages extracted for prompt augmentation.

---

### Local LLM Inference Engine

#### `RAGEngine.generate_stream_response(user_query, history, context)`

Streams response tokens from the local Ollama instance back to the client UI.

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `user_query` | `string` | **Required**. Current prompt input from user. |
| `history` | `list[dict]` | **Required**. Streamlit chat history session state list. |
| `context` | `string` | *Optional*. Retrived text chunks from vector database search. |

**Returns:** `Generator[str]` — Yields individual string tokens iteratively for real-time text streaming.

```


## Deployment

To deploy this project run

```bash
  npm run deploy
```


## Demo


## 🖼️ Demo

![Enterprise Local RAG Demo](https://raw.githubusercontent.com/your-username/your-repo-name/main/assets/demo.gif)

> 💡 **Live Preview:** Upload a PDF document in the sidebar to automatically index its content into ChromaDB and ask context-aware questions with real-time source verification.

## Documentation

[Documentation](https://linktodocumentation)


## ✨ Features

- 🔒 **100% Offline & Private:** Zero external API dependencies; runs fully on local hardware using Ollama.
- ⚡ **Vector Search & Retrieval:** Uses ChromaDB and HuggingFace embeddings (`all-MiniLM-L6-v2`) for fast semantic matching.
- 📄 **Robust PDF Processing:** Extracts text reliably from complex document layouts using `pdfplumber`.
- 🔍 **Verifiable Context (Proof of RAG):** Displays exact source passages in expandable UI elements to eliminate hallucinations.
- 💬 **Real-time Token Streaming:** Streams LLM responses word-by-word into a Streamlit interactive chat view.
- 🛠️ **Modular Architecture:** Production-ready code structure separating UI, document extraction, and vector engine modules.
## 🚀 About Me

I'm an **AI / ML, Deep Learning, and Generative AI Engineer** currently interning at **Arch Technologies**. My work focuses on building privacy-first, enterprise-grade AI solutions—specializing in local LLM deployment, Retrieval-Augmented Generation (RAG) pipelines, and Parameter-Efficient Fine-Tuning (PEFT/LoRA) using tools like Ollama, LangChain, ChromaDB, and Unsloth.

* 🔭 **Currently Working On:** Advanced local RAG systems, model quantization, and domain-specific LLM fine-tuning.
* 🛠️ **Core Skills:** Python, PyTorch, Deep Learning, Generative AI, LangChain, Streamlit, ChromaDB, Ollama, HuggingFace, Unsloth.
* 🎯 **Focus:** Building efficient, production-ready AI architectures and scalable machine learning workflows.
* 💼 **LinkedIn:** [www.linkedin.com/in/
hameed-ullah-khan-0abb05331
]
* 🐙 **GitHub:** [https://github.com/hameedullah034369-sudo]