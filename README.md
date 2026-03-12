# Configurable Workflow Decision Engine

## Overview

This project implements a configurable workflow decision system capable of processing structured requests, evaluating business rules, executing workflow stages, maintaining system state, and generating an audit trail for each decision.

The system is designed to handle real-world operational constraints such as dependency failures, retries, idempotency, and configurable workflow definitions.

---

## System Architecture

The architecture separates responsibilities into modular components:

Client Request
↓
FastAPI REST API
↓
Workflow Engine
↓
Rule Engine
↓
External Dependency (Credit Bureau Simulation)
↓
State Manager (Audit Logging)

### Components

**API Layer (FastAPI)**
Handles incoming HTTP requests and validates input schema using Pydantic.

**Workflow Engine**
Coordinates workflow execution using configuration defined in `workflow.json`.

**Rule Engine**
Evaluates dynamic business rules using request data.

**State Manager**
Tracks workflow state transitions and maintains audit logs.

**External Service Simulation**
Represents an external credit bureau API with random failure conditions to simulate real-world dependencies.

---

## Workflow Configuration

Workflows are defined in a configuration file:

```
configs/workflow.json
```

Example:

```json
{
  "workflow_name": "loan_application_workflow",
  "steps": [
    { "step_name": "validate_input", "type": "validation" },
    { "step_name": "credit_check", "type": "rule", "condition": "credit_score >= 700" },
    { "step_name": "manual_review", "type": "manual" }
  ]
}
```

This design allows workflows to be modified without changing application code.

---

## Key Features

### Configurable Workflows

Business workflows can be changed via configuration files rather than modifying application logic.

### Rule Evaluation Engine

Rules are dynamically evaluated based on request attributes.

### Idempotency

Duplicate requests are detected using request IDs to prevent repeated processing.

### Retry Mechanism

External service failures are handled using retry logic before marking a step as failed.

### Auditability

Every workflow stage is logged, enabling traceable and explainable decisions.

---

## API Endpoints

### Health Check

```
GET /
```

### Process Request

```
POST /process-request
```

Example request:

```json
{
  "request_id": "REQ101",
  "applicant_name": "Alice",
  "credit_score": 720,
  "income": 60000,
  "loan_amount": 15000
}
```

---

## Running the Application

Install dependencies:

```
pip install -r requirements.txt
```

Start the server:

```
uvicorn main:app --reload
```

Access API documentation:

```
http://127.0.0.1:8000/docs
```

---

## Failure Handling

The system simulates an unreliable external dependency (credit bureau API).
Failures trigger retry attempts before marking a step as failed.

---

## Scalability Considerations

Future improvements could include:

* persistent workflow state using a database
* asynchronous task queues (Celery / Kafka)
* rule DSL instead of dynamic evaluation
* distributed workflow execution

---

## Testing

Basic workflow tests are located in:

```
tests/test_workflow.py
```

---

## Conclusion

This implementation demonstrates a modular, configurable workflow system capable of handling rule evaluation, dependency failures, retries, idempotent processing, and auditability.

## Future Work

Persistent state storage and asynchronous task queues (e.g., Redis or Kafka) can be integrated for scalable workflow execution.
