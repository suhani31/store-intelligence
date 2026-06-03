# CHOICES.md

# Engineering Decisions and Trade-Off Analysis

This document explains the major engineering decisions made during the development of the Store Intelligence System and the alternatives that were considered.

The objective was to build a practical end-to-end solution that balances accuracy, simplicity, scalability, and implementation speed within the challenge constraints.

---

# Choice 1: Detection and Tracking Model Selection

## Selected

YOLOv8 + ByteTrack

---

## Alternatives Considered

### Faster R-CNN

Advantages:

* Strong detection accuracy
* Mature research foundation

Disadvantages:

* Slower inference speed
* Higher computational cost
* Less suitable for near real-time processing

---

### SSD

Advantages:

* Lightweight
* Faster than Faster R-CNN

Disadvantages:

* Lower detection accuracy
* More missed detections in crowded scenes

---

### DeepSORT

Advantages:

* Strong appearance-based tracking
* Better long-term identity preservation

Disadvantages:

* Higher computational overhead
* Additional feature extraction complexity
* Increased implementation effort

---

## Why YOLOv8 + ByteTrack Was Selected

The challenge prioritizes building a complete business intelligence system rather than maximizing detection accuracy.

YOLOv8 provides:

* Fast inference
* Strong detection quality
* Easy deployment
* Excellent community support

ByteTrack provides:

* Reliable multi-object tracking
* Low computational overhead
* Good handling of temporary occlusions
* Seamless integration with YOLO detections

This combination provides an effective balance between speed, simplicity, and accuracy.

---

## Trade-Off Accepted

Some tracking identity switches may occur during heavy occlusion or crowding.

This limitation was accepted because business metrics are more sensitive to overall visitor counting than perfect identity preservation.

---

# Choice 2: Event Schema Design

## Selected Schema

{
"timestamp":"2026-06-01T12:00:00",
"camera_id":"CAM_1",
"track_id":7,
"event_type":"PERSON_DETECTED"
}

---

## Alternative Considered

Directly computing analytics from tracker outputs.

---

## Why It Was Rejected

Coupling analytics directly to tracking results creates tight dependencies between components.

Future changes to the tracking system would require modifications throughout the analytics layer.

---

## Why Event-Based Architecture Was Selected

The event layer creates a clear separation between:

Detection

↓

Tracking

↓

Analytics

Benefits:

* Improved maintainability
* Easier debugging
* Cleaner architecture
* Future compatibility with streaming systems
* Better scalability

Events also provide an auditable record of system behavior.

---

## Trade-Off Accepted

Event generation introduces additional storage overhead.

This was considered acceptable because it improves transparency and future extensibility.

---

# Choice 3: API Design Decision

## Selected

REST APIs using FastAPI

---

## Alternatives Considered

### Flask

Advantages:

* Simple
* Lightweight

Disadvantages:

* No automatic OpenAPI documentation
* Requires more manual setup

---

### GraphQL

Advantages:

* Flexible querying
* Reduced over-fetching

Disadvantages:

* Increased implementation complexity
* Unnecessary for the challenge scope

---

## Why FastAPI Was Selected

FastAPI provides:

* Automatic Swagger documentation
* High performance
* Type validation
* Easy testing
* Rapid development

The challenge evaluation explicitly requires reviewers to validate endpoints quickly.

FastAPI significantly improves reviewer experience because APIs are automatically documented through Swagger UI.

---

## Trade-Off Accepted

FastAPI introduces slightly more structure compared to lightweight frameworks.

This trade-off was accepted because improved maintainability and API discoverability outweigh the additional setup.

---

# Additional Engineering Decision

## Analytics Storage

### Selected

JSON-Based Storage

---

### Alternative Considered

PostgreSQL Database

---

### Why JSON Was Selected

The challenge dataset is relatively small.

JSON files provide:

* Easy inspection
* Fast debugging
* Simple deployment
* Minimal infrastructure requirements

---

### Trade-Off Accepted

JSON storage is less scalable than a database solution.

However, for challenge-scale workloads it significantly reduces operational complexity.

---

# Final Design Philosophy

Throughout development, decisions were guided by four principles:

1. Functional correctness over complexity
2. Clear business value over model sophistication
3. Maintainability over premature optimization
4. Practical engineering trade-offs over theoretical perfection

The resulting system prioritizes reliability, transparency, and ease of evaluation while remaining extensible for future production-scale improvements.

## Choice 4: Storage Strategy

### Alternatives Considered

- PostgreSQL
- SQLite
- JSON Files

### Final Decision

JSON Files

### Reasoning

The challenge focuses on system functionality rather than database scaling.

JSON storage provides:

- Easy inspection
- Fast debugging
- Simple deployment
- No external dependency

For production deployment, PostgreSQL would be preferred.

### Alternatives Considered

- Real-Time Streaming
- Batch Processing

### Final Decision

Batch Processing

### Reasoning

The challenge clips are provided offline.

Batch processing allows deterministic evaluation and simpler debugging.

The architecture remains compatible with future streaming systems using Kafka or event queues.

### Reasoning

Raw visitor counts provide limited business value.

Funnel metrics transform detections into actionable retail insights.

The funnel endpoint estimates:

Store Entry
→ Browsing
→ Engagement
→ Checkout

This aligns with the challenge objective of deriving business intelligence from computer vision outputs.

The funnel stages are currently estimated using visitor progression assumptions.

In a production deployment these stages would be derived from zone transitions and checkout detections.