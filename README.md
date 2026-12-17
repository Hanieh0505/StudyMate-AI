# StudyMate AI 📚

An AI study assistant that turns a lesson PDF into a clear summary, answers questions grounded in the lesson with conversation memory, and generates practice quiz questions with a final score.

> **Status:** In progress — Phase 1 (core features working in the terminal)

## Why I'm building this

As a computer engineering student, I often need to turn long lesson PDFs into study material I can actually review. StudyMate AI is my hands-on project to learn AI engineering by building a real tool I use myself — every line written and understood, not copied.

## What works today

- **Summarize** — reads a lesson PDF and generates a structured summary
- **Ask** — answers your questions using only the lesson text, says so when the answer is not covered, and remembers the conversation so follow-up questions work
- **Quiz** — generates 5 multiple-choice practice questions as structured JSON, numbers them, checks your answers, and shows your final score

## Roadmap

- [x] Connect to the Gemini API from Python (`google-genai`)
- [x] Keep the API key safe with `.env` (never in code, never in Git)
- [x] Read and extract text from a lesson PDF (`pypdf`)
- [x] Generate a structured summary
- [x] Answer questions grounded in the lesson text
- [x] Generate multiple-choice practice questions (structured JSON output)
- [x] Quiz question numbering and final score
- [x] Conversation memory with role-labelled history and a system instruction
- [ ] Memory summarization so long chats fit the context window
- [ ] Flashcards
- [ ] Add RAG with chunking and embeddings for large documents
- [ ] Deploy as a web app

## Tech stack

- Python
- Google Gemini API (`google-genai`)
- `pypdf` for PDF text extraction
- `python-dotenv` for environment variables

## Setup

```bash
python -m venv venv
venv\\Scripts\\activate        # Windows
pip install google-genai python-dotenv pypdf
```

Create a `.env` file with your own key (never commit it):

```
GEMINI_API_KEY=your_key_here
```

Put your lesson PDF in the project folder as `lesson.pdf`, then run:

```bash
python summarize.py   # ask questions about the lesson
python quiz.py        # practice questions from the lesson
```

## What I'm learning

- How LLM APIs work under the hood: client, request, response
- Why each project gets its own virtual environment
- Why secrets live in `.env`, not in code
- Prompt design: grounding answers in a document, and asking for structured JSON output
- Parsing and using structured model output in a real program
- Conversation memory: role-labelled history, system instructions, and context limits
