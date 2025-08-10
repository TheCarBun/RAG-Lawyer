# RAG Corporate Contract Analyzer 📝🤖

A privacy-first, offline tool for reviewing and analyzing corporate contracts using local LLMs and vector search. **No contract data ever leaves your machine.** 🔒

---

## Features ✨

- **Offline & Private:** All processing is done locally. No data is sent to any external AI provider. 🛡️
- **LLM-Powered Analysis:** Uses [Ollama](https://ollama.com/) to run large language models (LLMs) like Llama 3 entirely on your device. 🦙
- **Vector Search with ChromaDB:** Efficiently indexes and searches contract text using [ChromaDB](https://www.trychroma.com/) and the `all-MiniLM-L6-v2` embedding model. 🗂️
- **Legal Expert Agent:** Simulates a corporate lawyer, systematically reviewing contracts for risks, missing clauses, and legal issues. ⚖️
- **Customizable Instructions:** Easily adapt the legal review process for different contract types or requirements. 🛠️

---

## How It Works 🛣️

1. **Extract Contract Text:** PDF contracts are parsed and split into manageable chunks. 📄✂️
2. **Index Locally:** ChromaDB stores and indexes the contract using local embeddings. 🗃️
3. **LLM Agent Review:** An LLM agent (via Ollama) queries the contract for key clauses, analyzes risks, and generates a detailed legal report. 🕵️‍♂️
4. **No Cloud Required:** All steps run on your machine—ideal for sensitive or confidential documents. ☁️🚫

---

## Project Structure 🗂️

- `main.py` — Orchestrates the workflow: loads contract, indexes with ChromaDB, runs the LLM agent, and prints the report.
- `ragdb.py` — Handles ChromaDB initialization, document addition, and querying.
- `instructions.txt` — Contains the legal review instructions and systematic approach for the agent.
- `read_pdf.py` — Responsible for extracting and splitting PDF text.

---

## Requirements 📦

- Python 3.9+ 🐍
- [Ollama](https://ollama.com/) installed and running locally 🦙
- ChromaDB (`pip install chromadb`) 🗄️
- PDF extraction dependencies (e.g., `PyPDF2` or `pdfplumber`) 📑

---

## Usage 🚀

1. **Install Dependencies:**

```bash
pip install -r requirements.txt
```

2. **Install and Run Ollama:**

- [Download Ollama](https://ollama.com/download)
- Pull a model (e.g., Llama 3):
  ```bash
  ollama pull llama3
  ```

3. **Add Your Contract:**

- Place your contract PDF in the project directory. 📂
- Update the `filepath` in `main.py` to point to your contract.

4. **Run the Analyzer:**

```bash
python main.py
```

5. **View the Report:**

- The agent will print a detailed legal analysis of your contract to the console. 📊

---

## Security & Privacy 🔐

- **No Internet Required:** All AI inference and vector search are performed locally. 📴
- **No Data Sharing:** Your contracts and analysis never leave your device. 🏠

---

## Customization 🧩

- **Instructions:** Edit `instructions.txt` to tailor the legal review process. ✍️
- **Model:** Swap out the Ollama model in `main.py` for different LLMs as needed. 🔄

---

## License 📜

This project is provided for educational and private use. Review and adapt for your own legal and compliance requirements.

---

## Acknowledgements 🙏

- [Ollama](https://ollama.com/) for local LLM serving
- [ChromaDB](https://www.trychroma.com/) for vector search
- [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) for embeddings

---

**Private, offline contract review—powered by open-source AI.** 🚀🔒
