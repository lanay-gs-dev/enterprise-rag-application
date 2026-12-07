"""Run a real retrieval/answer workflow without downloading dependencies or models."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from enterprise_rag.ingestion import load_markdown_documents
from enterprise_rag.chunking import chunk_document
from enterprise_rag.lexical import search
from enterprise_rag.generation import answer_from_evidence
ROOT=Path(__file__).resolve().parents[1]
def ask(question):
    chunks=[c for d in load_markdown_documents(ROOT/'data/sample') for c in chunk_document(d)]
    evidence=search(question,chunks,allowed_levels=('public','internal','confidential'))
    return answer_from_evidence(question,evidence),evidence
if __name__=='__main__':
    answer,evidence=ask(' '.join(sys.argv[1:]) or 'Is multi-factor authentication required?')
    print(answer.text)
    for c in evidence: print(f'Evidence: {c.source_id} chars {c.start_char}:{c.end_char} score={c.score:.3f}')
