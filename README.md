# AI Notes Generator

A Python tool that reads `.txt` and `.pdf` documents and uses a local [Ollama](https://ollama.com/) LLM (`llama3.2`) to generate a concise summary and 10 multiple-choice questions (MCQs) in JSON format.

## Features

- **Document Parsing**: Extract text from `.txt` files and `.pdf` files (via `pymupdf`).
- **AI Summary Generation**: Generates a short, clear summary highlighting key points from the document.
- **MCQ Generation**: Generates exactly 10 multiple-choice questions with 4 options (`A`, `B`, `C`, `D`) and a `correct_answer` field in structured JSON format (retries up to 3 times if fewer or more than 10 questions are returned).

## Project Structure

```text
AI_Notes_Generator/
├── documents/              # Input documents (e.g., sample.txt, How_Businesses_Flop.pdf)
├── output/                 # Output directory
├── aiGenerator.py          # Ollama API integration for summaries and MCQs
├── documentReader.py       # PDF and TXT file readers
├── jsonSaver.py            # Placeholder for JSON saving functionality
├── main.py                 # Entry point script
└── requirements.txt        # Python dependencies
```

## Prerequisites

- **Python 3.8+**
- **Ollama** installed and running locally at `http://localhost:11434`
- The `llama3.2` model pulled in Ollama:
  ```bash
  ollama pull llama3.2
  ```

## Installation

1. **Clone the repository** (or open the project directory):
   ```bash
   cd AI_Notes_Generator
   ```

2. **Create and activate a virtual environment** (recommended):
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Ensure Ollama is running locally (`ollama serve` if not already running as a service).
2. Place your input file in the `documents/` folder (by default, `main.py` reads `documents/sample.txt`; you can also switch to `read_pdf(...)` for PDF files).
3. Run the script:
   ```bash
   python main.py
   ```

### Example Output

The script prints the generated summary followed by the 10 MCQs formatted as JSON:

```json
{
    "mcqs": [
        {
            "question": "Question here?",
            "options": {
                "A": "Option 1",
                "B": "Option 2",
                "C": "Option 3",
                "D": "Option 4"
            },
            "correct_answer": "A"
        }
    ]
}
```
