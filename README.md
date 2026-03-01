# Real-Time Fraud Monitoring with Grafana

## Project Overview

This project simulates real-time banking transactions, applies deterministic fraud rules, stores results in PostgreSQL (RDS-compatible), and enables dashboarding in Grafana.

## Business Problem

Fraud monitoring often starts with basic scripts that are difficult to scale, review, or productionize. This repository demonstrates a practical progression from prototype data ingestion to an engineering-ready MLOps/Data Engineering project structure.

## Architecture Diagram (Textual)

```
Synthetic Transaction Generator (Faker)
        |
        v
Rule Engine (fraud decision policy)
        |
        v
PostgreSQL (banking_data table)
        |
        v
Grafana Dashboards (KPIs, rule triggers, risk visibility)
```

Runtime orchestration is handled by a Python pipeline with configurable batch and interval controls.

## Tech Stack

- Python 3.11+
- PostgreSQL (AWS RDS-compatible)
- Grafana
- Faker
- psycopg2
- GitHub Actions (CI)

## Project Structure

```
.
├── .github/workflows/ci.yml
├── configs/
│   └── .env.example
├── docs/
│   ├── dagshub_setup.md
│   ├── grafana_queries.md
│   ├── portfolio_ready.md
│   ├── repository_audit.md
│   └── technical_deep_dive.md
├── notebooks/
├── src/
│   └── fraud_monitoring/
│       ├── config.py
│       ├── database.py
│       ├── generator.py
│       ├── main.py
│       ├── pipeline.py
│       └── rules.py
├── tests/
│   ├── test_config.py
│   └── test_rules.py
├── app.py
├── db_config.py
├── Makefile
├── pyproject.toml
├── requirements.txt
└── requirements-dev.txt
```

## Setup Instructions

1. Clone repository and enter project.

```bash
git clone <repo-url>
cd real-time-fraud-monitoring-grafana
```

2. Create and activate virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

4. Configure environment variables.

```bash
cp configs/.env.example .env
# Edit .env values for your database
```

5. Export env vars to session.

```bash
set -a
source .env
set +a
```

6. Run one batch test ingestion.

```bash
python app.py --once
```

7. Run continuous ingestion.

```bash
python app.py
```

## CI/CD Overview

CI workflow (`.github/workflows/ci.yml`) runs on push/pull request:

- setup Python 3.11
- install dependencies
- run unit tests

Recommended next step:
- extend CI with lint (`ruff`), type-check (`mypy`), and deployment stages.

## Data Versioning Strategy

Current baseline:
- relational transaction storage in PostgreSQL
- repository excludes generated artifacts and local caches

Recommended enhancement:
- use DVC for dataset and model lineage when moving from synthetic data to historical or labeled fraud datasets.

## Model Tracking Strategy

Current project is rule-based (no ML model version yet).

Recommended evolution:
- integrate MLflow for experiment tracking when adding model-based fraud scoring.
- track features, thresholds, metrics, and model versions per environment.

## Deployment Strategy

Current:
- Python process generates and inserts transactions into PostgreSQL.

Production path:
- containerize service
- deploy via ECS/Kubernetes
- isolate environments (`dev`, `staging`, `prod`)
- promote immutable releases through CI/CD

## Security Considerations

- DB credentials are environment-driven, not hardcoded.
- `.gitignore` blocks `.env`, keys, and local artifacts.
- Notebook outputs should be sanitized before commit.
- Use least-privilege DB users and network-restricted connectivity.

## Lessons Learned

- Separation of concerns materially improves maintainability and testability.
- Even rule-based systems benefit from CI and architecture discipline.
- Documentation quality directly impacts interview and code review outcomes.

## Future Improvements

1. Add streaming ingestion (Kafka/Kinesis) instead of loop-based producer.
2. Introduce anomaly/model scoring and MLflow tracking.
3. Add drift and alerting logic.
4. Add IaC (Terraform/CDK) for reproducible infra.
5. Add integration tests against ephemeral PostgreSQL service.

## Additional Documentation

- Audit report: `docs/repository_audit.md`
- Technical deep dive: `docs/technical_deep_dive.md`
- Portfolio assets: `docs/portfolio_ready.md`
- Grafana queries: `docs/grafana_queries.md`
- DagsHub + DVC setup: `docs/dagshub_setup.md`
