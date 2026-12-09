# ThinkWise AI Web 2.0

A local research workspace built with HTML, CSS, vanilla JavaScript and Node.js built-ins. No Streamlit, npm install, pip install, build step or virtual environment required. Node.js 20+ is required. Python 3.10+ is only needed for PDF extraction; pypdf 5.9.0 is bundled with its separate license.

## Windows quick start (CMD)

1. Extract the ZIP, or copy its contents into your existing project after backing up your files. Keep your existing `.env` and database. This ZIP contains no real keys and uses `.env.template` to avoid overwriting `.env.example`.
2. Open the folder containing `package.json` in File Explorer. Type `cmd` in the address bar and press Enter.
3. If `.env` does not already exist, run `copy .env.template .env`. Open `notepad .env` and enter your new private key. If a key was in `.env.example`, move it into `.env`, remove it from the example, and revoke and replace any shared key.
4. Run `node --version` (20 or newer) and `python --version` if using PDFs. No installation of dependencies.
5. Run `node server/local.mjs` or double-click `start.cmd`.
6. Open http://127.0.0.1:8789. Keep CMD running. Stop with Ctrl+C.

### NVIDIA configuration

```env
LLM_PROVIDER=nvidia
NVIDIA_API_KEY=YOUR_NEW_PRIVATE_KEY
NVIDIA_MODEL=nvidia/nemotron-3.5-lightning-30b-a3b
PORT=8789
MAX_UPLOAD_MB=15
```

Model ID is copied from your previous config; live access is not verified. Use Settings → List available models and Test connection. The official NVIDIA endpoint is selected automatically, and the invalid old OPENAI_BASE_URL is ignored. If the selected provider has no key, another configured provider is selected. Supported: NVIDIA, Gemini, Groq, OpenRouter, OpenAI, Ollama (local Ollama server must already be running). Use matching `GEMINI_API_KEY`, `GROQ_API_KEY`, `OPENROUTER_API_KEY`, `OPENAI_API_KEY` and `*_MODEL`. Legacy OPENAI_API_KEY prefixes are recognized. Providers have access/usage quotas and may charge. Optional `TAVILY_API_KEY` enables Tavily search. Restart after changing `.env`.

## Features and boundaries

- Responsive chat-style UI, light/dark theme, prompt shortcuts, follow-up context (last six messages), stop generation, streaming, and a 90-second upstream idle timeout. Private reasoning is not displayed.
- Quick, Standard and Deep modes control report length and instructions, not provider-specific reasoning settings.
- PDF, TXT, Markdown, CSV attachments (five files, 15 MB each by default). Bundled parser extracts selectable text locally (up to 100 pages/400k characters per document). No OCR. Keyword-weighted retrieval ranks overlapping chunks and falls back to broad passages for summaries. This replaces scikit-learn TF-IDF and is not semantic vector search.
- Optional best-effort DuckDuckGo HTML search or Tavily when configured. Snippets are not verified full-text evidence. Search failure is reported; generation continues without live evidence.
- Evidence IDs [W1] and [D1], page references, source links, Markdown download, and browser Print / Save PDF. Reports auto-save to `data/web-history.json`; search, reopen or delete. Old SQLite records remain untouched and are not automatically imported. Attachments remain in memory for the session; excerpts may appear in saved reports.
- Loopback-only server, fixed provider URLs, no remote scripts/CDNs, text-safe Markdown rendering, request size limits. Single-user academic prototype, not hardened for public deployment.

## Structure

```
server/local.mjs   HTTP server, streaming, AI requests, history
server/core.mjs    configuration, retrieval, search, PDF bridge
server/extract.py  local PDF extraction
public/index.html interface
public/style.css  responsive styles
public/app.js     browser behavior
vendor/pypdf/     bundled parser and separate license
.env.template     example settings (no secrets)
start.cmd         one-click Windows launcher
package.json      start/test scripts (no dependencies)
tests/            core tests
LICENSE           MIT license
```

## Demo and tests

In CMD: `set THINKWISE_MOCK=1` then `node server/local.mjs`. Demo output is explicitly labeled and does not call an API. Stop and run `set THINKWISE_MOCK=` to disable demo. Run `node --test tests/*.test.mjs` from project folder. Live model access is unverified. Verify sources and claims. Prompts and selected document excerpts are sent to model provider; web queries are sent to search provider. Do not upload sensitive documents. The MIT license covers project code, not third-party services or bundled parser (see its license).
