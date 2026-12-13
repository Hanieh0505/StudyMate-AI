# StudyMate AI 📚

An AI study assistant that turns a lesson PDF into a clear summary, practice questions, and flashcards.

> **Status:** In progress — Phase 1 (first LLM API integration)

## Why I'm building this

As a computer engineering student, I often need to turn long lesson PDFs into study material I can actually review. StudyMate AI is my hands-on project to learn AI engineering by building a real tool I use myself — every line written and understood, not copied.

## Roadmap

- [x] Connect to the Gemini API from Python (`google-genai`)
- [x] Keep the API key safe with `.env` (never in code, never in Git)
- [ ] Read and extract text from a lesson PDF
- [ ] Generate a structured summary
- [ ] Generate practice questions and flashcards
- [ ] Add RAG: ask questions grounded in the lesson itself
- [ ] Deploy as a web app

## Tech stack

- Python
- Google Gemini API (`google-genai`)
- `python-dotenv` for environment variables

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install google-genai python-dotenv
```

Create a `.env` file with your own key (never commit it):

```
GEMINI_API_KEY=your-key-here
```

Then run:

```bash
python first_call.py
```

## What I'm learning

- How LLM APIs work under the hood: client, request, response
- Why each project gets its own virtual environment
- Why secrets live in `.env`, not in code
- Prompt design for summaries, questions, and flashcards
