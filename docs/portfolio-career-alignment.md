# Builder-first portfolio and interview guide

## Positioning

**Hands-on AI and automation builder with enterprise data governance and technology consulting experience.**

Suggested LinkedIn headline draft:

> AI Solutions & Intelligent Automation | Python, RAG & Agentic Workflows | Enterprise Data Governance & Technology Consulting | AWS

Suggested summary draft:

> I build practical AI and automation applications for enterprise and small-business problems. My background in data governance and technology consulting helps me translate business requirements into explainable workflows, accountable data practices and working software. My portfolio includes document retrieval with cited answers, metadata and data-quality assistance, bounded tool-using agents, and operational analytics with human-reviewed automation. I’m pursuing hands-on opportunities across AI solutions engineering, generative AI, intelligent automation and enterprise technology consulting.

Use AWS experience descriptions tied to work you can demonstrate; do not imply a certification or a currently live deployment without confirming it. These are drafts; no LinkedIn or résumé changes were published.

## What to feature

1. **Enterprise AI Applications (`enterprise-rag-application`)** — primary public pin. Lead interview preparation with Governance Workbench for a governance consulting interview; lead with RAG and the service agent for AI roles.
2. **Small Business Operations Insights (`small-business-ops-insights`)** — second public pin. Shows shipping an analytics-to-action workflow, auditability and business impact logic.

There are only two substantive public application repositories at present. Do not fill six pins with weak or private work. The new apps are runnable subprojects; they are not separate repositories. Consider extracting them later once you have practiced their demos and can explain the implementation. Private work should remain private. Pin changes were not applied because the connected GitHub tools do not expose profile pin management.

## Interview talking points

| Project | Architecture and technical decision | What to demonstrate | Limitation to explain |
| --- | --- | --- | --- |
| Governance Workbench | CSV profiler → explainable classification → glossary/quality recommendations → owned SQLite catalog | Duplicate identifier, invalid email, rule rationale, catalog registration and export | Rules need stewardship and classifier evaluation; optional local model is not yet live-tested |
| Enterprise RAG | Validated metadata → chunks → permitted labels → lexical scoring → cited extraction/refusal | Ask supported and unsupported questions, inspect chunk ID and character offsets, explain evaluation limits | Conservative extraction, limited development evaluation, no production identity |
| Agentic Service Desk | Planner/state loop → allowlisted policy and asset tools → evidence gate → draft action receipt | Trace tool sequence, reject unauthorized tools and exhaust step budget | Default planner is deterministic; local LLM mode needs live validation; adapters are synthetic |
| Operations Insights | CSV validation → attendance/fee metrics → explainable outreach rules → idempotent queue → reviewer transitions | Repeat queue creation, approve and complete a task, inspect audit events | Estimated fees are not cash revenue; flags are not churn predictions; reviewer is not authenticated |

## Résumé language grounded in implemented work

- Built a local Python data governance workbench for metadata profiling, business glossary drafts, explainable sensitive-column classification and data quality recommendations, with accountable ownership and SQLite persistence.
- Implemented traceable document retrieval and cited extractive answers, with refusal behavior and a recorded 25-case development evaluation identifying both successes and remaining failures.
- Built a bounded tool-using service workflow with policy/catalog tools, scope checks, step budgets and review receipts; added an optional local model planner.
- Delivered a synthetic business analytics MVP with measurable attendance/fee metrics and an idempotent outreach queue with human review and audit events.

Do not describe these new projects as production deployed, fully autonomous, enterprise integrated or measured business savings. Keep prior employment outcomes separate from portfolio results. Model integrations are implemented but not live-validated here.

## Practice so you can speak to the code

For each project: run the demo, change a synthetic input, predict the output, trace one function and explain one failed or blocked case. Focus first on `profile_csv`, `save_asset`, `search`, `answer_from_evidence`, `ServiceAgent.run`, `analyze`, `enqueue` and `transition`. Be comfortable explaining why rules and human review remain useful alongside AI. Connect catalog and stewardship decisions to governance experience, and requirements-to-implementation tradeoffs to consulting experience. Risk supports the design; it need not be your professional headline.
