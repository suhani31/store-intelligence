# Store Intelligence System

## Overview

This project is a Store Intelligence System built for the Purplle Tech Challenge 2026.

The system processes CCTV footage, detects visitors using computer vision, tracks customer movement across frames, generates event streams, computes visitor analytics, exposes APIs through FastAPI, and visualizes insights using a Streamlit dashboard.

The solution demonstrates an end-to-end retail analytics pipeline from video ingestion to business intelligence reporting.

---

## Features

- Person Detection using YOLOv8
- Multi-frame Visitor Tracking using ByteTrack
- Event Generation Pipeline
- Visitor Analytics
- Advanced Visitor Analytics
- Funnel Metrics
- Health Monitoring API
- FastAPI Service Layer
- Interactive Streamlit Dashboard

---

## Project Structure

store-intelligence/

├── detect.py

├── track.py

├── extract_events.py

├── analytics.py

├── advanced_analytics.py

├── api.py

├── dashboard.py

├── analytics.json

├── advanced_analytics.json

├── events.json

├── yolov8n.pt

├── README.md

├── DESIGN.md

└── CHOICES.md

---

## Detection Pipeline

The detection pipeline performs the following stages:

1. Read CCTV footage
2. Detect persons using YOLOv8
3. Track visitors using ByteTrack
4. Generate structured events
5. Store events in events.json
6. Compute analytics
7. Serve metrics via APIs
8. Display insights on dashboard

---

## Running the Project

### Step 1

Install dependencies

pip install ultralytics fastapi uvicorn streamlit pandas

### Step 2

Generate tracking events

python track.py

python extract_events.py

### Step 3

Generate analytics

python analytics.py

python advanced_analytics.py

### Step 4

Run FastAPI

uvicorn api:app --reload

API URL:

http://127.0.0.1:8000/docs

### Step 5

Run Dashboard

streamlit run dashboard.py

Dashboard URL:

http://localhost:8501

---

## APIs

GET /

GET /analytics

GET /advanced-analytics

GET /stores/{store_id}/metrics

GET /stores/{store_id}/funnel

GET /health

---

## Sample Results

- Total Unique Visitors: 17
- Total Events: 943
- Most Active Visitor: Track ID 1
- Average Visitor Appearances: 55.47

---

## Technologies Used

- Python
- YOLOv8
- ByteTrack
- FastAPI
- Streamlit
- Pandas
- JSON
- OpenCV

---

## Future Improvements

- Multi-camera identity matching
- Real-time event streaming
- Customer journey heatmaps
- Queue analytics
- Dwell time analysis
- Cloud deployment



## AI-Assisted Development

This project was developed with selective AI-assisted support for documentation drafting, debugging assistance, code refactoring suggestions, and implementation validation.

All architecture decisions, event schema design, detection pipeline logic, business metric definitions, and API behavior were manually reviewed and finalized by the author.

AI tools were used as productivity aids only. Final engineering decisions were made based on the challenge requirements, expected reviewer evaluation criteria, and system behavior observed during testing.

---

## Business Metrics Generated

The system transforms raw CCTV observations into business-relevant retail intelligence metrics.

Generated metrics include:

* Total Unique Visitors
* Total Detection Events
* Visitor Activity Frequency
* Most Active Visitor
* Average Visitor Appearances
* Store Entry Estimates
* Browsing Stage Estimates
* Customer Engagement Estimates
* Checkout Funnel Estimates

These metrics allow retail teams to estimate customer flow, engagement levels, and conversion behavior using CCTV footage.

---

## Edge Cases Considered

The system design includes consideration for several real-world retail scenarios:

### Re-Entry Handling

Visitors may temporarily leave the camera view and reappear later. ByteTrack-based tracking helps reduce duplicate visitor creation.

### Staff Movement

Store staff often remain visible for long durations. High-frequency track IDs can be identified separately from regular customers during analysis.

### Occlusion

Temporary occlusions caused by shelves, counters, or other visitors are partially mitigated through object tracking continuity.

### Group Entry

Multiple visitors entering together are processed independently through person-level detection and tracking.

### Tracking Loss

Short-term tracking interruptions may occur due to crowd density or motion blur. Event generation remains robust through frame-level tracking aggregation.

---

## Docker Execution

The entire solution can be executed using Docker.

### Build and Run

docker compose up --build

### Stop Containers

docker compose down

### FastAPI Access

http://localhost:8000/docs

### Dashboard Access

http://localhost:8501

---

## API Validation Results

Sample execution generated the following results:

### Health Endpoint

Status: healthy

Store Status: active

### Analytics

Total Unique Visitors: 17

Total Events: 943

### Advanced Analytics

Most Active Visitor: Track ID 1

Appearances: 390

Average Visitor Appearances: 55.47

### Funnel Metrics

Store Entries: 17

Browsing Stage: 13

Engaged Customers: 10

Checkout Stage: 6

---

## Observability

The system provides basic observability through:

* FastAPI endpoint monitoring
* Health endpoint validation
* Structured JSON analytics outputs
* Docker container logs
* Event generation outputs
* Dashboard-based visualization

These capabilities help verify pipeline execution and system stability.

---

## Testing Approach

The project was tested across the following stages:

1. Detection Pipeline Execution
2. Event Generation Validation
3. Analytics Generation
4. Advanced Analytics Computation
5. API Endpoint Validation
6. Docker Deployment Validation
7. Dashboard Rendering Validation

All core components were executed successfully before submission.

---

## Submission Evidence

The submission assets folder contains screenshots demonstrating:

* Successful Docker execution
* FastAPI documentation interface
* Health endpoint response
* Analytics endpoint response
* Advanced analytics endpoint response
* Funnel endpoint response
* Metrics endpoint response
* Dashboard execution

These screenshots serve as execution evidence for reviewer verification.

---

## Future Enhancements

Potential future improvements include:

* Multi-camera visitor re-identification
* Real-time event streaming
* Heatmap generation
* Dwell time estimation
* Queue analytics
* Staff/customer classification
* Cloud-native deployment
* Distributed event processing

These enhancements can further improve retail intelligence accuracy and scalability.

## Business Objective

The primary business metric for this system is Offline Store Conversion Rate.

Conversion Rate = Purchasing Customers / Total Unique Visitors

The detection layer improves visitor counting accuracy, while the analytics and API layers transform raw detections into actionable retail insights.

The system is designed to help store operators understand:

- Visitor traffic
- Funnel drop-offs
- Customer engagement
- Store performance trends