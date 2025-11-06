# LLM Knowledge Extractor

A FastAPI-based service that extracts knowledge and insights from text using Large Language Models (LLMs). The service analyzes text to extract summaries, topics, sentiment, and keywords, storing the results in a SQLite database for easy search and retrieval.

## Design Choices

The project is structured using FastAPI and SQLAlchemy to create a clean, maintainable, and scalable architecture. FastAPI was chosen for its excellent performance, automatic OpenAPI documentation, and type safety through Pydantic models. SQLAlchemy provides a powerful ORM layer that abstracts the database operations and makes it easy to switch between different SQL databases if needed in the future. The separation between models, schemas, and business logic allows for easy testing and maintenance while following clean architecture principles.

## Setup Instructions

1. Clone the repository:

   ```bash
   git clone https://github.com/RobinHood-Arrow/LLM-Knowledge-Extractor.git
   cd LLM-Knowledge-Extractor
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # Unix/MacOS
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root with your OpenAI API key and Database URL:
   ```
   OPENAI_API_KEY=your_api_key_here
   DATABASE_URL=your_database_url_here
   ```

## Running the Service

1. Start the FastAPI server:

   ```bash
   python app.py
   ```

   Or alternatively:

   ```bash
   uvicorn app:app --reload
   ```

2. Access the API documentation at:
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## API Endpoints

### POST /analyze

Analyzes provided text and extracts insights including:

- Summary
- Title
- Topics
- Sentiment
- Confidence Score
- Keywords

### GET /search

Search through analyzed texts by topic or keyword.

## Trade-offs and Future Improvements

1. Currently using SQLite for simplicity and ease of setup, though for production environments, a more robust database like PostgreSQL would be recommended.
2. The search functionality uses simple substring matching within JSON arrays. In a production environment, this could be enhanced with full-text search capabilities or more sophisticated matching algorithms.
3. Error handling could be more comprehensive with custom exception classes and more detailed error messages.
4. The current implementation processes requests synchronously. For better scalability, background processing could be implemented for long-running analysis tasks.
5. The API currently only supports processing one text at a time. A batch processing endpoint could be added to handle multiple texts efficiently, reducing API calls and improving throughput for bulk analysis tasks.
