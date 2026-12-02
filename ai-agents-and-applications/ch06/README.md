# Chapter 6: ChromaDB ingestion and RAG from scratch

A notebook that loads Paestum text into a ChromaDB collection, queries it, then builds a small RAG chatbot on top: retrieve the best chunk, put it in a prompt, ask the LLM.


## Setup

Run all commands from the workspace root (`ai-agents-and-applications/`).

```bash
uv sync --all-packages
cp .env.example .env   # skip if you already have .env
```

Set these in `.env`:

| Variable | Purpose |
|----------|---------|
| `OPENAI_API_KEY` | Key for OpenAI or your gateway |
| `OPENAI_BASE_URL` | OpenAI-compatible endpoint. Delete the line to use OpenAI directly |
| `OPENAI_MODEL` | Model name. Defaults to `gpt-5-nano` if unset |

The notebook reads these with `python-dotenv`, so it no longer prompts for the key.

## Run it

**VS Code:** open `ch06/06-chromadb-ingestion-and-querying.ipynb`, then pick **Select Kernel** > **Python Environments** > `.venv`.

**Browser:**
```bash
uv run jupyter notebook ch06/06-chromadb-ingestion-and-querying.ipynb
```

The first `query` call downloads Chroma's default embedding model (a small ONNX MiniLM, about 80 MB) to `~/.cache/chroma`. It needs internet access once.

## What the notebook covers

| Section | Contents |
|---------|----------|
| Ingestion | Create an in-memory Chroma client and collection, add three Paestum passages with metadata |
| Q&A | Query the collection with `n_results=1` and `3` |
| RAG from scratch | Retrieve one chunk, build a prompt, call the LLM |
| Naive vs. safer prompt | A trick question ("how many columns?") shows the model inventing an answer. The safer prompt tells it to say "I do not know" |
| Chatbot | `my_chatbot(question)` wires retrieval, prompt and LLM together |

The Chroma client is in-memory, so the collection is rebuilt each time you run the notebook from the top.

## Files

| File | Contents |
|------|----------|
| `06-chromadb-ingestion-and-querying.ipynb` | The notebook |
| `Paestum-Britannica.txt` | Longer Paestum source text |
| `Prompt_section_6_1_1.txt` | Prompt example from section 6.1.1 |
