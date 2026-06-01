# Store Intelligence API

## Features

- Customer detection using YOLOv8
- Event ingestion API
- Metrics API
- Funnel analytics
- Anomaly detection
- Health monitoring

## Run

pip install -r requirements.txt

python -m uvicorn app.main:app --reload

## API Docs

http://127.0.0.1:8000/docs

## Tests

python -m pytest

## Test Results

All 6 automated tests passed successfully using pytest.

## AI Usage

AI tools were used to:
- Generate initial project structure
- Compare FastAPI and Flask
- Compare YOLOv8 with alternative models
- Generate initial test cases

All generated content was manually reviewed and modified.