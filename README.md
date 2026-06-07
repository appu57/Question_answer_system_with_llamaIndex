# ⚡ Enterprise Semantic Knowledge Base (QA with Documents)

A production-grade, asynchronous **Retrieval-Augmented Generation (RAG)** system built with **LlamaIndex** and **Streamlit**. This application enables users to upload unstructured documents (PDFs, TXT files) and execute high-performance semantic lookups against them in real time.

The architecture is explicitly optimized to eliminate standard RAG bottlenecks by leveraging **zero disk I/O in-memory stream processing**, **global service caching**, and **asynchronous token streaming**.

---

## 🏗️ Architecture Blueprint

Unlike baseline implementations that rebuild indexes on every button click and freeze the main application thread, this project implements enterprise-level design patterns:

* **Hot Caching (`@st.cache_resource`):** Ingestion services and large language models (LLMs) bootstrap exactly once during the server init frame and remain cached in system memory.
* **Session State Storage (`st.session_state`):** Vector indices are mapped and pinned specifically to individual user session states. Document embeddings are computed **once** upon upload; subsequent queries execute within milliseconds.
* **Asynchronous Orchestration (`asyncio`):** Network execution calls to downstream API endpoints leverage non-blocking async loops (`aquery`), ensuring the primary UI web server thread never hangs.
* **In-Memory Virtual Pipeline:** Eliminates local scratch disk writes by consuming Streamlit binary uploads via memory-buffered `BytesIO` data streams, completely avoiding multi-user file race collisions.

## 🛠️ The Tech Stack

| Component | Technology | Role |
| :--- | :--- | :--- |
| **Framework Orchestrator** | `LlamaIndex` | Manages node parsing, embedding orchestration, retrieval contexts, and prompt synthesis mappings. |
| **User Interface Layer** | `Streamlit` | Operates the real-time front-end layout and token stream rendering. |
| **Inference Engine (LLM)** | `Groq (Llama 3.3 70B Versatile)` | Ultra-low latency enterprise reasoning model handling final contextual summarization. |
| **Embedding Matrix** | `HuggingFace (bge-small-en-v1.5)` | Local vector representation mapping model running locally on CPU/GPU. |
| **Binary File Extractor** | `PyPDF (PdfReader)` | Extracts raw structural content from document streams in-memory. |

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have the lightweight Python environment manager `uv` installed. If not, install it via:
```bash
pip install uv

```markdown
### 2. Environment Configuration
Create a `.env` file in the root directory of your project and assign your Groq API credentials:

```env
GROQ_API_KEY=gsk_your_secure_api_key_here
