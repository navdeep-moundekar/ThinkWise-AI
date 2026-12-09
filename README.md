<div align="center">

# ThinkWise AI

### LLM-Powered Deep Research & Intelligent Thinking Assistant

An LLM-powered generative AI research workspace for exploring questions, analyzing documents and producing structured, source-informed reports.

![AI ML](https://img.shields.io/badge/AI%2FML-Engineering-2563EB)
![Deep Learning](https://img.shields.io/badge/Deep_Learning-Model_Integration-7C3AED)
![LLM](https://img.shields.io/badge/LLM-Research_Assistant-111827)
![Generative AI](https://img.shields.io/badge/Generative_AI-Research-0D9488)
![NLP](https://img.shields.io/badge/NLP-Text_Retrieval-475569)
![RAG](https://img.shields.io/badge/RAG-Lexical_Retrieval-0369A1)
![Node.js](https://img.shields.io/badge/Node.js-20%2B-339933?logo=node.js&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES_Modules-F7DF1E?logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![HTML](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue)

**Web 2.0 · Academic project · Local-first architecture**

[Overview](#overview) · [Features](#features) · [Architecture](#architecture) · [Skills](#technical-skills-demonstrated) · [Setup](#getting-started) · [Usage](#usage)

</div>

## Overview

ThinkWise AI is a research assistant that combines pretrained large language models, optional web search, local document extraction and keyword-weighted evidence retrieval in a single browser interface. It helps students, developers and researchers investigate complex topics, summarize documents, compare perspectives and organize findings into readable research briefs.

The Web 2.0 edition replaces the earlier Streamlit interface with a lightweight Node.js HTTP server and a vanilla JavaScript frontend. It requires no npm dependency installation, build step or Python virtual environment. Python is used specifically for PDF extraction through the bundled pypdf library.

### Problem statement

Research often involves switching between search engines, documents and AI chat applications. ThinkWise AI brings these activities into one workspace, allowing users to supply relevant evidence, choose a response depth and inspect source references alongside generated answers.

## LLM capabilities

ThinkWise AI provides a unified language-model experience: conversational question answering, evidence-grounded research, document summarization, contextual follow-ups and streamed text generation. Its research pipeline combines pretrained deep learning models with lexical retrieval and structured prompting. ThinkWise AI is the application layer, not a separately trained foundation model.

## Features

| Feature | Description |
|---|---|
| AI research chat | Ask questions and receive streamed Markdown responses. |
| Language model selection | NVIDIA, Gemini, Groq, OpenRouter, OpenAI and local Ollama. |
| Research modes | Quick, Standard and Deep control instructions and output token budgets. |
| Document analysis | PDF, TXT, Markdown and CSV attachments. |
| Evidence retrieval | Overlapping text chunks ranked using keyword frequency and inverse document frequency-style weighting. |
| Optional web research | Best-effort DuckDuckGo search or Tavily when configured. |
| Source references | Web evidence IDs such as `[W1]` and document IDs such as `[D1]`, with page references. |
| Conversation context | Up to six recent messages are included in follow-up requests. |
| Research history | Completed reports are saved locally and can be reopened, searched or deleted. |
| Export | Markdown download and browser Print / Save as PDF. |
| User interface | Responsive chat layout, light/dark theme, prompt shortcuts and cancellation. |
| Model settings | List models and test model connectivity. |
| Offline demonstration | Explicitly labeled mock responses for testing without live model inference. |

## Architecture

```mermaid
flowchart TD
    U[User] --> UI[HTML CSS JavaScript interface]
    UI --> S[Node.js HTTP server]
    S --> R[Research orchestration]
    UI --> E[Document extraction]
    E --> P[Python and bundled pypdf]
    P --> UI
    R --> D[Keyword-weighted document retrieval]
    R --> W[Optional web search]
    D --> C[Evidence and conversation context]
    W --> C
    C --> L[Pretrained LLM inference]
    L --> T[Streaming response]
    T --> UI
    T --> H[Local JSON research history]
    UI --> X[Markdown or browser PDF export]
```

### Research pipeline

1. Accept a research question, selected model, response depth and optional attachments.
2. Extract selectable text from PDFs using Python; decode supported text files in Node.js.
3. Split document text into overlapping chunks and rank relevant passages using keyword weights.
4. Optionally retrieve web search snippets and assign evidence identifiers.
5. Assemble the prompt with research instructions, selected evidence and recent conversation context.
6. Send the request to the selected LLM provider and stream visible response text to the browser.
7. Save completed reports to local JSON history and allow export.

This is a retrieval-augmented generation-style workflow using lexical retrieval. It does not use embeddings, a vector database or a custom-trained language model.

## Technical skills demonstrated

### Artificial Intelligence, Machine Learning & Deep Learning

| Skill / domain | Application in ThinkWise AI |
|---|---|
| Artificial Intelligence (AI) | Intelligent question answering, document analysis and research assistance. |
| AI/ML Engineering | Integration of pretrained models into a complete application, inference orchestration, model selection and error handling. |
| Machine Learning (ML) | Application of pretrained ML models through inference; no custom model training. |
| Deep Learning | Integration of pretrained deep neural language models; neural network training and architecture design are outside the project scope. |
| Large Language Models (LLMs) | Multi-provider model selection, chat completions, context management and streamed inference. |
| Generative AI | Evidence-informed answers, summaries and structured research reports. |
| Transformer-based models | Application-level use of pretrained language models where supported by the selected provider. |
| Natural Language Processing (NLP) | Tokenization, text normalization, overlapping chunks and keyword-weighted passage ranking. |
| Retrieval-Augmented Generation (RAG) | Lexical retrieval of document passages and optional web snippets to augment model prompts. |
| Information Retrieval | Term frequency and inverse-document-frequency-style weighting, relevance ranking and evidence selection. |
| Prompt Engineering | Mode-specific instructions, evidence-aware prompts, context limits and citation guidance. |
| AI inference and orchestration | Provider configuration, model discovery, response streaming, cancellation and timeout handling. |
| Responsible AI | Evidence identifiers, uncertainty disclosures and source verification guidance. |

### Software engineering & full-stack development

| Skill | Application in ThinkWise AI |
|---|---|
| Python programming | PDF parsing, byte streams, JSON serialization and error handling. |
| JavaScript / ES modules | Asynchronous programming, promises, fetch, streams and modular code. |
| Node.js backend development | HTTP routing, request validation, filesystem operations and child processes. |
| Frontend development | HTML, CSS, responsive layout, DOM manipulation and interactive chat. |
| Backend communication | Structured requests, model discovery and external search. |
| Data processing and management | Document extraction, text chunking, JSON history, queued writes and temporary-file replacement. |
| Security fundamentals | Environment variables, loopback binding, origin checks, CSP and request limits. |
| Software testing | Node.js built-in test runner and assertions for configuration and retrieval. |
| Software engineering | Separation of concerns, dependency vendoring, documentation and Git version control. |

> **Scope:** This project demonstrates applied AI/ML and deep learning model integration, not training neural networks from scratch, fine-tuning LLMs, or developing custom ML algorithms. Its retrieval system is lexical rather than embedding-based. Model quality and availability depend on the configured provider.

## Technology stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, vanilla JavaScript |
| Backend | Node.js 20+, native HTTP and filesystem modules |
| PDF processing | Python 3.10+, bundled pypdf 5.9.0 |
| AI | NVIDIA, Google Gemini, Groq, OpenRouter, OpenAI, Ollama |
| Search | DuckDuckGo HTML search, optional Tavily |
| Storage | Local JSON files |
| Streaming | Provider SSE parsed by backend; NDJSON streamed to browser |
| Testing | `node:test`, `node:assert/strict` |

## Project structure

```text
ThinkWise-AI/
├── public/
│   ├── index.html          # Browser interface
│   ├── style.css           # Responsive styling and themes
│   ├── app.js              # Browser interaction and server communication
│   └── icon.svg            # Application icon
├── server/
│   ├── local.mjs           # HTTP server, research orchestration, LLM streaming, history
│   ├── core.mjs            # Configuration, retrieval, web search, PDF bridge
│   └── extract.py          # Python PDF text extraction
├── vendor/
│   └── pypdf/              # Bundled PDF library; retain third-party notices
├── data/
│   └── web-history.json    # Local research history (runtime data; keep private)
├── tests/
│   └── core.test.mjs       # Configuration and retrieval tests
├── .env                    # Local private configuration; NEVER commit
├── .gitignore              # Git exclusions
├── package.json            # Node.js metadata and start/test scripts
├── start.cmd               # Windows launcher
├── README.md               # Project documentation
├── LICENSE                 # Project license
├── CONTRIBUTING.md         # Contribution guidelines
└── SECURITY.md             # Security guidance
```

## Getting started

### Prerequisites

- Node.js 20 or newer.
- Python 3.10 or newer for PDF attachments only.
- Private provider credentials for live cloud AI, or a running local Ollama server with a suitable model.
- Internet access for cloud providers and live web search.

### 1. Clone the repository

```bash
git clone https://github.com/navdeep-moundekar/ThinkWise-AI.git
cd ThinkWise-AI
```

Alternatively, download the repository ZIP and extract it. Verify that the `vendor/` folder is present for PDF support.

### 2. Configure the language model

Create a private `.env` file and configure a supported pretrained language model. For local inference with an already running Ollama installation and downloaded model:

```dotenv
LLM_PROVIDER=ollama
OLLAMA_MODEL=llama3.2
PORT=8789
MAX_UPLOAD_MB=15
```

For hosted inference, configure the selected provider's credentials and model in `.env`. Use Settings to select an available model and test the connection. Restart after changing configuration. Never publish credentials.

### 3. Start the application

```bash
node server/local.mjs
```

Alternatively, run `npm start` or double-click `start.cmd` on Windows. No `npm install` or `pip install` is required for the bundled edition.

Open **http://127.0.0.1:8789** in your browser. Keep the terminal running. Press `Ctrl+C` to stop the server.

## Usage

1. Open Settings and choose a configured provider and model.
2. Test the connection before starting live research.
3. Enter a question, for example: *Compare supervised and unsupervised learning with practical examples.*
4. Choose Quick, Standard or Deep mode.
5. Optionally attach documents or enable web search.
6. Submit the question and inspect the streamed answer and evidence references.
7. Ask follow-up questions, reopen saved reports or export the response.

### Research modes

| Mode | Purpose | Requested maximum output tokens |
|---|---|---:|
| Quick | Concise answers | 1,000 |
| Standard | Explanations and examples | 2,400 |
| Deep | Structured research briefs with limitations and competing perspectives | 5,000 |

These modes change prompt instructions and output budgets, not the provider's private reasoning effort.

### Document support

The interface supports up to five PDF, TXT, Markdown or CSV attachments, with a default limit of 15 MB per file. PDF extraction is limited to the first 100 pages and approximately 400,000 characters; scanned image-only PDFs require OCR, which is not included. CSV is processed as text, not as a statistical dataframe.

## Testing and offline demo

Run the existing core tests:

```bash
npm test
```

The tests cover environment parsing, provider selection and retrieval ranking. They do not establish live provider availability.

PowerShell offline demo:

```powershell
$env:THINKWISE_MOCK = '1'
node server/local.mjs
```

After stopping the server, disable demo mode with `Remove-Item Env:THINKWISE_MOCK`. Demo answers and evidence are synthetic and explicitly labeled.

## Troubleshooting

| Issue | Suggested action |
|---|---|
| Model authentication failure | Check the private key and provider access. |
| HTTP 429 | Check rate limits, credits and quotas; try another configured provider. |
| Model not found | List available models in Settings. |
| Slow response or timeout | Try Quick mode or another model. The server has a 90-second upstream idle timeout. |
| PDF extraction fails | Check Python on PATH, bundled pypdf and whether the PDF contains selectable text. |
| Web search fails | Continue without live evidence or configure Tavily. |

## Security, privacy and limitations

- Never commit `.env`, private credentials, private attachments or personal research history. If a key has been published, revoke and rotate it and remove sensitive material from repository history.
- Prompts and selected document excerpts are sent to the chosen model provider; search queries are sent to the search provider.
- The server binds to localhost and is designed as a single-user academic prototype, not a hardened public service.
- Generated claims and evidence references may be incorrect. Web snippets are preliminary evidence, not verified full-text research.
- Live model availability, costs and quotas depend on external providers. Local Ollama requires its own installed server and model.
- No custom LLM training, semantic vector search, OCR or production authentication is implemented.

## Future scope

Potential improvements include semantic retrieval, OCR, richer citation verification, automated integration tests, database-backed history, user authentication and deployment hardening. These are proposed enhancements, not current features.

## License

The original project code is distributed under the MIT license; see [LICENSE](LICENSE). Bundled pypdf retains its own license and notices. External model and search services are subject to their respective terms.

## Author

**Navdeep Moundekar** — AI/ML and software development project.

GitHub: [navdeep-moundekar](https://github.com/navdeep-moundekar)

---

<div align="center">

**ThinkWise AI — Research, analyze, understand.**

</div>
