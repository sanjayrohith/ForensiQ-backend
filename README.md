
# ForensiQ-backend

ForensiQ-backend is an Explainable AI backend for document forensics, built with FastAPI. It analyzes uploaded documents using metadata, visual, and linguistic modules to assess document authenticity and flag potential tampering.

## Features

- **Document Analysis API**: Upload documents for automated forensic analysis.
- **Modular Analysis**:
  - **Metadata**: Checks file creation/modification times.
  - **Visual**: Assesses image sharpness for signs of recompression.
  - **Linguistic**: Detects writing style deviations across document pages.
- **Aggregated Risk Scoring**: Combines module results into a final risk score and verdict.

## API Endpoints

- `GET /`: Health check endpoint.
- `POST /api/analyze`: Upload a document (PDF/image) for analysis.

## Quickstart

1. **Install dependencies**:
	```
	pip install -r requirements.txt
	```

2. **Run the server**:
	```
	uvicorn app.main:app --reload
	```

3. **Analyze a document**:
	- Use a tool like Postman or `curl` to POST a file to `/api/analyze`.

## Project Structure

- `app/main.py`: FastAPI app and routing.
- `app/api/analyze.py`: API endpoint for document analysis.
- `app/services/`: Analysis modules (metadata, visual, linguistic, aggregator).
- `app/utils/file_utils.py`: File upload handling.
- `uploads/`: Uploaded files storage.

## Requirements

- Python 3.8+
- See `requirements.txt` for dependencies.

## Example Request

```bash
curl -F "file=@yourfile.pdf" http://localhost:8000/api/analyze
```

## License

MIT License
