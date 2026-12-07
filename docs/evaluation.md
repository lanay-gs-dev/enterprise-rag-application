# Evaluation

Run `python3 evals/offline_eval.py` from the repository root. The evaluator executes ingestion, chunking, lexical retrieval and extractive answer generation against 25 existing golden cases, and writes per-question results to `evals/offline_results.json`.

Current result: **25/25 passed**, using an explicitly authorized synthetic evaluator role. Checks include expected source retrieval, expected text appearing in the answer, expected refusal behavior and citation ID membership in retrieved evidence. Empty citation lists on refusals pass the membership check, so the 25/25 ID result must not be described as factual accuracy or citation entailment.

A broad security-control paraphrase initially failed; a general requirement-phrasing normalization now resolves it and is covered by a regression test. The development set was used while adjusting the evidence gate; it is not held out. Lexical matching and small hand-authored tests cannot establish generalized answer correctness. Injection checks cover a few explicit attack patterns, not adversarial robustness.

Unit tests separately cover traceability, excluded security labels, unrelated questions, malicious instructions, glossary privacy boundaries, tool allowlists, step budgets and workflow approval transitions. See `docs/refresh-validation.md` for passed, skipped and blocked suites.

Next: create a held-out dataset with paraphrases, ambiguous questions, conflicting policy dates, multi-source answers, numeric insufficiency and adversarial documents. Measure answer entailment and citation completeness independently of retrieval hit rate. Compare lexical, dense and hybrid retrieval on identical authorized corpora before selecting a production backend. Do not invent LLM judge scores.
