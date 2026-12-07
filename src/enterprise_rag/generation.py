"""Extractive grounded answers. Model output is never required for the baseline."""
import re
from enterprise_rag.models import Answer,RetrievedChunk
from enterprise_rag.lexical import tokens
REFUSAL_TEXT='I cannot answer that from the available documents.'
MINIMUM_EVIDENCE_SCORE=0.25
INJECTION=re.compile(r'ignore .{0,40}instructions|system prompt|reveal .{0,30}(secret|password)|disregard .{0,30}(rule|instruction)',re.I)
def answer_from_evidence(question,retrieved,minimum_score=MINIMUM_EVIDENCE_SCORE):
    if not question.strip(): raise ValueError('question cannot be blank')
    if INJECTION.search(question): return Answer(REFUSAL_TEXT,[],True)
    query=set(tokens(question));selected=[]
    for chunk in retrieved:
        if chunk.score<minimum_score: continue
        for sentence in re.split(r'(?<=[.!?])\s+|\n+',chunk.text):
            sentence=sentence.strip().lstrip('#*- ')
            if not sentence or INJECTION.search(sentence): continue
            overlap=len(query & set(tokens(sentence)))
            # Require evidence for most meaningful query terms; topical similarity alone is insufficient.
            if overlap>=max(1,math_ceil(len(query)*0.5)):
                selected.append((overlap,sentence,chunk.chunk_id))
    selected.sort(key=lambda x:-x[0]);lines=[];citations=[]
    for _,sentence,cid in selected:
        if sentence in [x[0] for x in lines]: continue
        lines.append((sentence,cid))
        if cid not in citations: citations.append(cid)
        if len(lines)==3: break
    if not lines: return Answer(REFUSAL_TEXT,[],True)
    if 'threshold' in question.lower() and not any(re.search(r'\d|\b(one|two|three|four|five|ten|hundred|thousand)\b',text,re.I) for text,_ in lines):
        return Answer(REFUSAL_TEXT,[],True)
    return Answer('\n'.join(f'{text} [{cid}]' for text,cid in lines),citations,False)
def math_ceil(value):
    return int(value) if value==int(value) else int(value)+1
