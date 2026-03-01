# Portfolio Ready Assets

## 1) Short LinkedIn Version

Built a production-style real-time fraud monitoring project with Python, PostgreSQL (RDS), and Grafana, including modular architecture, rule-engine testing, secure env-based configuration, and CI automation.

## 2) Technical CV Version

Refactored a rule-based fraud monitoring pipeline into a production-oriented codebase with:
- layered Python architecture (`config`, `rules`, `generator`, `database`, `pipeline`)
- secure runtime configuration and improved repository hygiene
- unit tests and GitHub Actions CI
- technical documentation for architecture, trade-offs, and interview narratives

## 3) 60-Second Pitch

I transformed a prototype fraud monitoring script into a professional MLOps-ready repository. I modularized the ingestion and rule engine, centralized secure configuration, added tests and CI, and created interview-grade architecture and operational documentation. The system now better demonstrates production engineering discipline while remaining simple enough for fast iteration.

## 4) 5-Minute Technical Pitch

Problem:
The original project worked, but it was monolithic and difficult to evolve safely.

What I changed:
- Separated business rules from infrastructure code.
- Added structured config validation and CLI overrides.
- Implemented test coverage for critical fraud decision logic.
- Added CI workflow to enforce baseline quality.
- Sanitized notebook outputs and standardized project structure.
- Delivered full technical documentation and portfolio narratives.

Impact:
The project moved from demo script quality to production-style engineering quality, making it significantly stronger for technical interviews and code reviews.

Next technical steps:
- add streaming transport (Kafka/Kinesis)
- integrate ML scoring + MLflow tracking
- implement drift monitoring and alerting
- formalize IaC-based deployment pipelines
