# summarizer

A small command-line tool that summarizes a text/markdown article into Chinese using an OpenAI-compatible chat completion API, streaming the result to the terminal.

## Features

- Reads an article from any UTF-8 text file
- Summarizes in Chinese (≤ ~200 characters: main idea + 3 key points, in Markdown)
- Streams output token by token
- Retries on rate limits and timeouts (3 retries, 60s timeout)
- Friendly error messages for invalid API keys (401), rate limits (429), and timeouts

## Requirements

- Python ≥ 3.15
- [uv](https://docs.astral.sh/uv/)

## Setup

1. Install dependencies (uv will create `.venv` and use `.python-version`):

   ```bash
   uv sync
   ```

2. Configure environment variables — copy the template and fill in your own values:

   ```bash
   cp .env.example .env
   ```

   | Variable   | Description                                  | Example                        |
   |------------|----------------------------------------------|--------------------------------|
   | `API_KEY`  | API key for your OpenAI-compatible provider  | `sk-...`                       |
   | `BASE_URL` | Base URL of the API                          | `https://api.openai.com/v1`    |
   | `MODEL`    | Model name to call                           | `gpt-4o-mini`                  |

   `.env` is git-ignored and must never be committed.

## Usage

```bash
uv run summarizer sample_article.md
```

`sample_article.md` is an original sample article about how large-model services are gradually absorbing common Agent engineering patterns — handy for trying the tool out.

## Project structure

```
.
├── pyproject.toml          # project metadata & dependencies
├── .env.example            # environment variable template
├── sample_article.md       # sample input
└── src/
    └── summarizer/
        └── __init__.py     # CLI entry point & summarizer logic
```

## License

No license is specified yet. Add one before reusing this code elsewhere.
