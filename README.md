# DevOps Quality Automation Artefact — Implementation Snippets

Supplementary material for the paper:

> **"A DevOps Artefact for Automated Code Quality Monitoring in CI/CD Pipelines"**  
> Diogo Rocha — CISTI 2026 (Lecture Notes in Networks and Systems, Springer)

This repository contains simplified, anonymised code excerpts from the three key implementation components of the artefact described in the paper. The artefact source code is proprietary; each snippet is intentionally reduced to its essential logic and relies exclusively on publicly documented interfaces, making it sufficient to reproduce an equivalent implementation.

## Snippets

| File | Component | Description |
|------|-----------|-------------|
| [`snippets/cli_invocation.py`](snippets/cli_invocation.py) | Automation script | GitHub Copilot CLI invocation pattern |
| [`snippets/github_actions_template.yml`](snippets/github_actions_template.yml) | CI/CD pipeline | Reusable GitHub Actions workflow template (Go example) |
| [`snippets/sonar_extract.py`](snippets/sonar_extract.py) | Metrics extractor | SonarQube REST API metrics extraction |

## Architecture Overview

The artefact consists of three integrated components:

1. **Automation Script** — orchestrates GitHub Copilot invocations via the CLI (`gh copilot suggest`) to generate unit tests for target repositories
2. **Reusable CI/CD Pipeline** — GitHub Actions workflow template that builds, tests, and triggers SonarQube analysis on every pull request
3. **Metrics Extractor** — scheduled job that queries the SonarQube REST API and aggregates quality metrics (coverage, bugs, vulnerabilities, security hotspots) into a historical dataset

## Citation

If you use this material in your research, please cite the original paper (BibTeX entry to be added upon publication).
