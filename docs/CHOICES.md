# Choices

## Detection Model Selection

Several models were considered including YOLOv8, YOLOv9 and RT-DETR.

AI suggested YOLOv8 because it provides strong real-time performance and has excellent community support.

YOLOv8 was selected because the challenge focuses on rapid development and reliable object detection. It can detect people accurately while maintaining fast inference speed.

## Event Schema Design

The event schema was designed around customer behaviour.

Each event contains:
- event_id
- visitor_id
- store_id
- event_type
- timestamp

This structure supports metrics, funnels and anomaly detection.

AI suggested adding confidence values and metadata fields. This recommendation was accepted because it improves observability.

## API Architecture Choice

FastAPI was selected over Flask because it provides automatic OpenAPI documentation, validation and better developer productivity.

AI suggested both FastAPI and Flask. FastAPI was chosen because Swagger documentation is automatically generated and makes testing easier.