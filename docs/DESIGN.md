# Design

## System Overview

The Store Intelligence system processes retail store CCTV footage and generates customer analytics in real time.

## Architecture

1. Detection Layer
- YOLOv8 detects people from CCTV footage.
- Tracking is used to identify visitors.
- Structured events are generated.

2. Event Ingestion Layer
- FastAPI receives events through /events/ingest.
- Events are validated using Pydantic models.
- Duplicate events are ignored.

3. Analytics Layer
- Metrics endpoint calculates visitors and conversion rates.
- Funnel endpoint tracks customer journeys.
- Anomaly endpoint detects unusual situations.

4. Monitoring Layer
- Health endpoint checks system status.
- Service availability is continuously monitored.

## AI-Assisted Decisions

AI tools were used to compare YOLOv8 with alternative detection models. AI suggested YOLOv8 because of its balance between speed and accuracy. The final decision was accepted because the challenge required a practical solution that could run on standard hardware.

AI was also used to generate initial test cases. The generated tests were manually reviewed and modified to verify endpoint behaviour and event validation.

## Future Improvements

- PostgreSQL storage
- Kafka event streaming
- Live dashboard
- Multi-camera tracking