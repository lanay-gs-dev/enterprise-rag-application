# Agentic Service Desk

A bounded tool-using agent for synthetic enterprise access requests and data quality incidents. Demonstrates state, tool selection, policy lookup, asset lookup, review routing and execution receipts.

```bash
cd projects/agentic_service_desk
python3 agent.py
python3 -m unittest discover -s tests -v
# Optional real local model tool selection; requires Ollama + llama3.2
python3 agent.py --ai
```

Default execution uses an explicit deterministic planner. `--ai` lets a local model choose each next tool using the evolving state. Tool outputs feed the next decision. The runtime validates the tool allowlist, ticket scope, prerequisites and six-step maximum independently of the model. There is no shell, email, cloud or source-system write tool. Output is a draft requiring human review; unknown owners block routing.

```mermaid
flowchart TD
    A[Synthetic ticket] --> B[Planner and state]
    B --> C[Allowlist and scope gate]
    C --> D[Policy lookup]
    C --> E[Asset lookup]
    D --> B
    E --> B
    C --> F[Evidence prerequisite gate]
    F --> G[Draft review action]
    G --> H[Human review and receipts]
```

## Interview talking points

- Trace one ticket through the three tools. Show how each output becomes observable state.
- Explain the difference between a fixed workflow and model-selected tool use; this app supports both and labels them honestly.
- Explain why the executor, rather than the prompt, enforces scope and prerequisites.
- Demonstrate malicious tool selection rejection and step-budget exhaustion with the tests.

## Limits

Local synthetic in-memory policy/catalog adapters; no actual ServiceNow/Jira connection or approvals UI. Live Ollama inference remains unverified here; planner boundary and execution gates are tested. No LangGraph claim: the small Python state machine keeps the core behavior easy to inspect and explain. Next: durable checkpoints, approved API adapters and labeled planning evaluations. AWS Step Functions/Lambda is a possible deployment architecture, not a deployed implementation.
