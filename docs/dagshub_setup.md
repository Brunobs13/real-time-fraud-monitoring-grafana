# GitHub + DagsHub Setup Guide

## Goal

Prepare this project for data/model lineage with DVC and optional DagsHub remote.

## 1) Initialize DVC

```bash
dvc init
```

## 2) Configure remote storage

Example for DagsHub remote:

```bash
dvc remote add -d storage <dagshub-dvc-remote-url>
```

## 3) Track artifacts

```bash
dvc add data/raw
dvc add models

git add data/raw.dvc models.dvc .gitignore
git commit -m "feat: track data and models with dvc"
```

## 4) Push artifacts

```bash
dvc push
git push origin main
```

## 5) Credentials

- Keep credentials in environment variables or secure credential managers.
- Never commit tokens or `.env` values.
