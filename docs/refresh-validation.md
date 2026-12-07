# Refresh validation — December 7, 2026

## Implemented

- Local BM25-style retrieval with security-label filtering before scoring.
- Extractive answers with per-sentence chunk citations, evidence threshold and unsupported-question refusal.
- Conservative instruction-pattern screening in questions and evidence. This is defense in depth, not a complete prompt-injection defense.
- Optional vector backend retained behind an explicit selection; Chroma imported lazily.
- Dependency-free core installation; API, UI and vector packages separated into bounded extras. Version ranges are compatibility policy, not a resolved lock or proof of current security.
- Governance Workbench and Agentic Service Desk under `projects/`, with independent walkthroughs.

## Measured evidence

`python3 evals/offline_eval.py` writes `evals/offline_results.json`: **25/25 existing golden cases passed**; all 25 cases had valid citation IDs (including empty citations for refusals). This is a small development dataset, not a held-out benchmark. ID validity does not establish answer entailment. Required-control phrasing is normalized and covered by a regression test. The conservative extractive method can also quote related facts without fully resolving ambiguous questions.

Generation tests: 4 passed; lexical/access/refusal tests: 5 passed; ingestion/chunking: 6 passed; mocked retrieval adapter: 2 passed. Governance: 5 passed, 1 live HTTP test skipped because socket binding is prohibited. Agent tools: 6 passed. The embedding, Chroma and FastAPI suite could not run locally, but subsequently passed on GitHub Actions: **24 root-suite tests at commit cc51224**, including embedding/model integration, Chroma and four API tests (blank and oversized request rejection included). Governance has 6 passing tests and the agent has 6. Operations Insights has 7 passing tests in its own repository: **43 distinct public application tests passed remotely**. The private Operations Intelligence project separately passed Ruff and its four existing tests; its unimplemented services remain explicitly documented. CI separates offline and optional integration jobs.

Verification links: https://github.com/lanay-gs-dev/enterprise-rag-application/actions/runs/47864852237 and https://github.com/lanay-gs-dev/small-business-ops-insights/actions/runs/47863870201 .

GitHub Actions additionally passed all six governance tests, including the real-port HTTP round trip. Live model inference and browser rendering are not verified. The current environment cannot install dependencies or bind an HTTP server. No screenshots are fabricated. The optional Streamlit interfaces are source implementations awaiting runtime verification.

## Security boundaries

The API and local web servers are development demonstrations, not authenticated enterprise deployments. Security metadata labels are not identity or authorization. The vector compatibility path filters results after retrieval; it must use a separately authorized index before production use. Do not expose these services publicly. New local servers bind loopback, reject cross-origin JSON writes, cap request sizes and render results with DOM text APIs. SQLite queries use parameters. All new examples use synthetic data only.

## Dependency review

Original dependencies had no version constraints or lockfile. The refresh isolates heavy optional components and adds upper bounds and Dependabot. Maintainer package listings reviewed: https://pypi.org/project/chromadb/ , https://pypi.org/project/fastapi/ , https://pypi.org/project/streamlit/ . Package installation and a live vulnerability database scan remain blocked locally. Do not interpret this as a clean CVE report. Generate and validate a lockfile in a network-enabled Python 3.12 environment before deployment.

## Architecture

```mermaid
flowchart TD
    A[Synthetic Markdown] --> B[Metadata validation and chunks]
    B --> C[Security-label filter]
    C --> D[Local lexical ranking]
    D --> E[Evidence and instruction checks]
    E --> F[Cited source sentences]
    E --> G[Refusal]
    F --> H[API or local CLI]
    G --> H
```

No new AWS deployment or resource was created. Existing deployment documentation describes prior work; this refresh did not revalidate its current live availability.
