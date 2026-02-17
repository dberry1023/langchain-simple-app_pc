# Simple LangChain App

A simple Flask API using LangChain to answer questions.

## Features
- RESTful API built with Flask
- LangChain integration with OpenAI
- Health check endpoint
- Question answering endpoint

## Setup Instructions

### Prerequisites
- Python 3.11+
- OpenAI API key

### Installation
1. Clone the repository
2. Copy `.env.example` to `.env` and add your OpenAI API key
3. Install dependencies:
```bash
   pip install -r requirements.txt
```

### Running the App
```bash
python app.py
```

The app will run on `http://localhost:5000`

## API Endpoints

### Health Check
```bash
GET /health
```

Response:
```json
{
  "status": "healthy"
}
```

### Ask a Question
```bash
POST /ask
Content-Type: application/json

{
  "question": "What is the capital of France?"
}
```

Response:
```json
{
  "question": "What is the capital of France?",
  "answer": "The capital of France is Paris."
}
```

## Testing with cURL
```bash
# Health check
curl http://localhost:5000/health

# Ask a question
curl -X POST http://localhost:5000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is Python?"}'
```

## Project Structure

## Next Steps
- Add Docker support
- Set up CI/CD pipeline
- Deploy to cloud platform
