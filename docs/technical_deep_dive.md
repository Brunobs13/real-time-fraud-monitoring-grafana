# Technical Deep Dive

## 1) Architectural Explanation

### End-to-end flow

1. Runtime loads configuration from environment variables.
2. Pipeline bootstraps PostgreSQL table if missing.
3. Batch loop generates synthetic transactions (`Faker`).
4. Rule engine evaluates each transaction (`rules.py`).
5. Records are persisted into PostgreSQL for Grafana dashboards.
6. Loop sleeps and repeats for near-real-time feed.

### Why this architecture

- Clear separation of concerns enables maintainability.
- Rule logic is independent and unit-testable.
- DB concerns are isolated from business decisioning.
- Runtime behavior can be tuned via env vars/CLI, no code edits.

### Trade-offs

- Pros:
  - strong readability and testability
  - safer future extension (streaming, feature store, model scoring)
- Cons:
  - more files than a one-script prototype
  - slight upfront complexity

### Alternatives considered

- Keep monolithic script:
  - fast but weak for team scale and interviews
- Move directly to Kafka + stream processing:
  - more scalable but unnecessary complexity for demo scope

## 2) Junior Interview Questions

### Q1: Why environment variables for DB config?

To avoid hardcoded credentials, support multiple environments, and simplify secure CI/CD deployment.

### Q2: Why separate `rules.py` from ingestion loop?

So business decisions are testable and can evolve independently from infrastructure concerns.

### Q3: Why keep synthetic generation with Faker?

It provides realistic, privacy-safe data for dashboard and pipeline validation.

### Q4: How do you ensure reproducibility?

- pinned dependencies
- deterministic CI tests
- centralized config
- documented setup and architecture decisions

## 3) Senior Interview Questions

### Q1: How would you productionize this?

- replace infinite loop process with containerized service
- add message queue (Kafka/Kinesis/SQS) for decoupled ingestion
- include dead-letter handling and retry strategy
- add autoscaling and health probes

### Q2: How would you evolve from rules to ML scoring?

- introduce feature extraction layer
- track experiments in MLflow
- deploy model serving endpoint
- run champion/challenger evaluation with fallback to rules

### Q3: How do you handle data drift and concept drift?

- monitor feature and decision distribution over time
- compare live distributions with baseline windows
- trigger retraining/review thresholds
- enforce governance with audit logs and model lineage

### Q4: Multi-environment strategy?

- separate infra/accounts for dev/staging/prod
- immutable artifacts promoted across environments
- per-environment secrets and least-privilege IAM

## 4) Critical Code Sections

### `src/fraud_monitoring/rules.py`

What it does:
- Encapsulates deterministic fraud decision policy.

Why it matters:
- Core business logic and easiest place for interview deep dive.

### `src/fraud_monitoring/pipeline.py`

What it does:
- Orchestrates generation, scoring, insertion, and loop cadence.

Why it matters:
- Operational heart of the system and a production scaling entrypoint.

### `src/fraud_monitoring/config.py`

What it does:
- Loads and validates all runtime configuration.

Why it matters:
- Prevents runtime failures due to missing/invalid deployment parameters.

### `.github/workflows/ci.yml`

What it does:
- Enforces minimum test quality on every push/PR.

Why it matters:
- Demonstrates engineering maturity and reduces regressions.
