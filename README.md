# Enterprise AI Applications

Hands-on Python applications for enterprise AI, data governance and controlled automation. Start with a working local demo, inspect the evidence and tests, and review the documented tradeoffs.

| Application | What it demonstrates | Start here |
| --- | --- | --- |
| Enterprise RAG | Validated document ingestion, traceable chunks, lexical retrieval, cited source sentences and refusals | `python3 scripts/offline_demo.py 'Is MFA required?'` |
| [Governance Workbench](projects/governance_workbench/README.md) | Metadata profiling, draft glossary, sensitive-column classification, quality recommendations and accountable ownership | `python3 projects/governance_workbench/server.py` |
| [Agentic Service Desk](projects/agentic_service_desk/README.md) | Stateful tool use, policy/catalog integration, execution gates and review receipts | `python3 projects/agentic_service_desk/agent.py` |

**Verified locally:** dependency-free core logic, CLI demos, in-memory HTTP handler workflows and the recorded RAG evaluation. **Verified on GitHub Actions:** governance real-port HTTP, embedding, Chroma and FastAPI tests. **Not yet verified:** browser rendering, live local model inference and current AWS deployment availability. See [validation and limits](docs/refresh-validation.md).

## Run

Python 3.10+; core demos require no credentials, package installation or paid services. Governance opens on `http://127.0.0.1:8765` after starting its server. Use synthetic data exclusively.

```bash
python3 scripts/offline_demo.py 'Do unused vacation days roll over?'
python3 evals/offline_eval.py
python3 -m unittest discover -s tests -p test_offline.py
python3 -m unittest discover -s projects/governance_workbench/tests
python3 -m unittest discover -s projects/agentic_service_desk/tests
```

The CLI demonstration explicitly grants its evaluator role access to all synthetic labels. Normal pipeline calls default to public/internal labels. Labels are not authentication. Do not expose demo services to real enterprise data.

## RAG architecture

```mermaid
flowchart TD
    A[Synthetic Markdown and metadata] --> B[Validate and chunk]
    B --> C[Filter permitted source labels]
    C --> D[BM25-style lexical retrieval]
    D --> E[Evidence sufficiency checks]
    E --> F[Extractive answer with chunk citations]
    E --> G[Unsupported-question refusal]
    F --> H[CLI or FastAPI]
    G --> H
```

The default answer path quotes source sentences. It is an explainable retrieval baseline, not free-form LLM generation. Local Ollama integrations in the governance and agent projects demonstrate optional generative/model-planning paths. Their contract tests do not establish live model quality.

## Optional integrations

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install '.[api,ui,vector]'
uvicorn api:app --host 127.0.0.1 --port 8000
streamlit run app.py
```

FastAPI provides `/health` and `/ask`. The response includes answer text, citation IDs, refusal status and retrieved evidence. The API currently uses the lexical runtime. To experiment with the vector implementation, call `build_sample_index(path, backend='vector')`; this downloads a sentence-transformer model and uses Chroma. Optional integrations could not be installed locally; their integration suite subsequently passed on GitHub Actions. Requirements are bounded, but a resolved lock and vulnerability scan remain pending.

## Evaluation and engineering decisions

The recorded development evaluation passes **25 of 25** existing golden questions. Citation IDs are valid in all cases; this is not a claim of 100% factual correctness. A required-control paraphrase regression is now covered; this small development set does not prove general answer quality. See [recorded results](evals/offline_results.json) and [evaluation notes](docs/evaluation.md).

- Separate metadata, retrieval, generation and presentation so failures can be inspected.
- Prefer a reproducible offline baseline before adding model and infrastructure dependencies.
- Keep ownership, evidence and human review visible in AI-assisted business workflows.
- Treat instructions in source documents and model responses as untrusted.
- Make production gaps explicit: no enterprise identity, production authorization or complete injection defense.

## AWS and consulting context

[Deployment notes](docs/deployment.md) and [AWS access map](docs/aws-access-control-map.md) preserve prior architecture work. This refresh did not provision resources or verify that an existing deployment is still live. S3, IAM, container hosting and observability remain useful interview topics when clearly separated from what was tested locally.

## Interview preparation

[Portfolio alignment and talking points](docs/portfolio-career-alignment.md) connects each working application to AI solutions engineering, data governance, automation and technology consulting roles. Each project includes a short code walkthrough and honest limitations.
