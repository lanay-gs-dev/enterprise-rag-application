# Architecture

The current default pipeline is dependency-free: `ingestion.py` validates document metadata; `chunking.py` creates stable traceable chunks; `lexical.py` filters allowed labels and scores chunks with a BM25-style formula; `generation.py` selects supporting source sentences with inline chunk IDs or refuses. `pipeline.py` coordinates the flow and `api.py` exposes an optional FastAPI interface.

```mermaid
flowchart TD
    A[Validated documents] --> B[Traceable chunks]
    B --> C[Label filter]
    C --> D[Lexical index and ranking]
    D --> E[Evidence gate]
    E --> F[Cited extraction]
    E --> G[Refusal]
    B --> H[Optional vector experiment]
```

The vector experiment uses sentence-transformers and Chroma and requires optional packages/model downloads. Its compatibility path filters returned results after ranking; production callers must build an authorized index or add pre-retrieval identity filtering. The lexical label filter is not an authentication system either.

The Governance Workbench and Agentic Service Desk are independent projects under `projects/`; their readmes document their own architecture and execution boundaries. Metadata persistence uses SQLite in the governance demo. Agent tool state and receipts are in memory. No cloud infrastructure is created by these applications.
