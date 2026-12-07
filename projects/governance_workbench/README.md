# Governance Workbench

A local data governance application that profiles synthetic CSV assets, registers accountable owners, drafts a business glossary, classifies sensitive columns and recommends measurable data quality rules.

## Run the working demo

Requires Python 3.10+. No packages, credentials or cloud account required:

```bash
cd projects/governance_workbench
python3 server.py
# Open http://127.0.0.1:8765
```

Click **Analyze**, inspect the duplicate customer identifier, invalid email and negative balance, then save the asset and export the metadata. The SQLite catalog persists metadata and ownership between runs. Do not submit real data.

```bash
python3 -m unittest discover -s tests -v
```

An alternative Streamlit UI is available as `app.py` if Streamlit is installed.

## Implemented

- CSV shape and size validation; numeric type inference; null and distinct counts.
- Explainable name and value-pattern classification, including email and SSN patterns.
- Draft glossary generation from curated terminology and fallback templates.
- Optional **real local LLM inference** through Ollama for glossary enrichment. Install Ollama and obtain `llama3.2` separately; inference sends column names and types, never raw cell values. Model output is length/type checked and remains a draft.
- Candidate not-null, identifier uniqueness, email-format and nonnegative-amount rules with observed violation counts and rationale.
- SQLite asset registration with accountable owner; metadata JSON export.

The default mode is deterministic governance assistance, not generative AI. The local model integration is covered by a mocked contract test; live model output has not been validated in this environment.

## Architecture

```mermaid
flowchart TD
    A[Local browser] --> B[CSV validation]
    B --> C[Profiler and classification rules]
    C --> D[Draft glossary and quality recommendations]
    D --> E[Steward review]
    C --> F[Optional local Ollama]
    F --> E
    E --> G[SQLite metadata catalog]
    E --> H[JSON export]
```

## Design decisions you can explain

Rules keep classification evidence inspectable; a model improves wording without becoming the source of truth for sensitive-data decisions. Metadata is separated from source values. SQLite makes the ownership workflow tangible without infrastructure costs. Recommendations do not change source data. A negative balance can be valid, so the recommendation explicitly requires business review.

## Limitations and next steps

Local single-user demo; no production authentication, RBAC, enterprise connectors, lineage graph, approval history or exhaustive PII detection. Current save replaces the asset with the same name. Do not expose the development server publicly. CSV names themselves could contain sensitive information; only use synthetic metadata with local inference. Next steps: steward approval history, configurable classification policies, classifier precision/recall evaluation and read-only catalog connectors. AWS is a proposed deployment direction, not a deployed feature.

## Interview walkthrough (3 minutes)

1. Explain the business problem: inconsistent meaning, ownership and quality across spreadsheets.
2. Run the sample, identify duplicate customer IDs and missing email, and show the recommendation evidence.
3. Explain why glossary wording is AI-assisted while classification remains explainable.
4. Register an owner and export the report; explain how a steward would approve definitions.
5. Discuss one limitation honestly: classification needs a labeled evaluation corpus before enterprise use.

Practice tracing `profile_csv` → `save_asset` → `list_assets` in `core.py`. Describe this as a portfolio implementation; use work examples separately to explain your governance experience.
