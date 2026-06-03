# DESIGN.md

# Store Intelligence System Design

## Problem Statement

Retail stores generate large volumes of CCTV footage but extracting meaningful business insights from raw video is difficult.

The objective of this system is to transform CCTV footage into structured visitor intelligence by:

* Detecting visitors
* Tracking movement across frames
* Generating structured events
* Computing business metrics
* Serving insights through APIs and dashboards

The focus of the challenge is not perfect computer vision accuracy but the creation of an end-to-end intelligence pipeline that converts video observations into actionable retail analytics.

---

# High-Level Architecture

CCTV Video

↓

YOLOv8 Person Detection

↓

ByteTrack Multi-Object Tracking

↓

Structured Event Generation

↓

Analytics Processing Layer

↓

FastAPI Service Layer

↓

Streamlit Dashboard

---

# System Components

## 1. Detection Layer

### Purpose

Identify all visible persons within CCTV footage.

### Implementation

YOLOv8 is used for person detection.

Each frame is processed independently and only person-class detections are retained.

### Output

Each detection contains:

* Bounding Box Coordinates
* Confidence Score
* Frame Number

Example:

{
"bbox":[120,80,300,450],
"confidence":0.91,
"class":"person"
}

---

## 2. Tracking Layer

### Purpose

Maintain a consistent identity for visitors across frames.

### Implementation

ByteTrack assigns a persistent Track ID to each detected person.

Instead of treating every frame independently, ByteTrack links detections across time.

### Benefits

* Reduces duplicate counting
* Handles short occlusions
* Supports visitor-level analytics
* Improves event consistency

Example:

Visitor A

Frame 10 → Track ID 7

Frame 50 → Track ID 7

Frame 100 → Track ID 7

---

## 3. Event Generation Layer

### Purpose

Convert raw tracking outputs into structured business events.

### Event Schema

{
"timestamp":"2026-06-01T12:00:00",
"camera_id":"CAM_1",
"track_id":7,
"event_type":"PERSON_DETECTED"
}

### Design Rationale

Events provide a stable abstraction layer between computer vision and analytics.

Analytics logic does not directly depend on model outputs.

This improves maintainability and future scalability.

---

## 4. Analytics Layer

### Purpose

Transform low-level events into business metrics.

### Metrics Generated

* Total Unique Visitors
* Total Events
* Visitor Appearance Frequency
* Most Active Visitor
* Average Visitor Appearances

### Business Value

Retail managers are interested in customer behaviour rather than raw detections.

This layer bridges the gap between technical outputs and business insights.

---

## 5. Funnel Computation Layer

### Purpose

Estimate visitor progression through a simplified retail funnel.

### Stages

Store Entry

↓

Browsing

↓

Engaged Customer

↓

Checkout

### Design Assumption

Since checkout counters and transaction data are unavailable, funnel stages are estimated using visitor activity patterns.

This approach produces meaningful conversion estimates while remaining consistent with the available CCTV-only data.

---

## 6. API Layer

### Purpose

Expose metrics and analytics to external systems.

### Technology

FastAPI

### Available Endpoints

GET /

GET /analytics

GET /advanced-analytics

GET /stores/{store_id}/metrics

GET /stores/{store_id}/funnel

GET /health

### Design Benefits

* Automatic OpenAPI documentation
* High performance
* Easy integration
* Minimal deployment overhead

---

## 7. Dashboard Layer

### Purpose

Provide visual access to generated insights.

### Technology

Streamlit

### Displayed Information

* Visitor Counts
* Event Counts
* Funnel Metrics
* Advanced Analytics

This allows non-technical users to quickly interpret system outputs.

---

# Edge Case Handling

## Re-Entry

A visitor leaving the frame and reappearing shortly afterwards may retain the same tracking identity through ByteTrack.

This reduces duplicate visitor creation.

## Occlusion

Temporary loss of visibility due to shelves or crowding is partially handled through tracking continuity.

## Staff Movement

Visitors with unusually high appearance counts can be flagged for potential staff classification.

## Group Entry

Each detected individual receives an independent track ID.

Group arrivals therefore do not affect visitor counting logic.

---

# Scalability Strategy

The architecture intentionally separates detection, events, analytics, and serving layers.

Future upgrades can include:

* Kafka Event Streaming
* PostgreSQL Storage
* Redis Caching
* Multi-Camera Tracking
* Cloud Deployment
* Real-Time Analytics

without significant architectural redesign.

---

# AI-Assisted Decisions

AI assistance was used for documentation support, implementation validation, debugging suggestions, and architectural review.

Final engineering decisions, event schema design, tracking logic, analytics definitions, API structure, and business assumptions were manually evaluated and implemented.

The goal was not to maximize model complexity but to build a practical and maintainable end-to-end retail intelligence system aligned with business requirements.

## Edge Case Handling

The challenge footage contains several real-world retail scenarios.

The system was designed with the following assumptions:

### Re-Entry Handling

A customer leaving and re-entering may receive a new track ID. This can slightly over-count visitors. ByteTrack was selected because it minimizes ID fragmentation compared to simpler trackers.

### Staff Movement

Long-duration tracks with unusually high appearance counts are likely staff members. These can be filtered in future versions using dwell-time thresholds.

### Partial Occlusion

Temporary occlusions may cause short tracking interruptions. ByteTrack's association strategy helps reconnect tracks after brief losses.

### Group Entry

Multiple customers entering simultaneously are handled through independent detections and track assignments.

### Camera Noise

False detections are reduced through YOLO confidence thresholds.