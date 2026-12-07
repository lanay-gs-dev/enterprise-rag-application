"""Dependency-free BM25 retrieval baseline with explicit access filtering."""
import math
import re
from collections import Counter
from enterprise_rag.models import RetrievedChunk
STOP=set('a an the is are do does what which how when where who for to of in on and or be should must can have employees company'.split())
def tokens(text):
    text=text.lower().replace('mfa','multi factor authentication').replace('must use','required')
    return [t.rstrip('s') for t in re.findall(r'[a-z0-9]+',text) if t not in STOP]

def search(question,chunks,k=3,allowed_levels=('public','internal')):
    if not question.strip(): raise ValueError('question cannot be blank')
    if not 1<=k<=20: raise ValueError('k must be between 1 and 20')
    candidates=[c for c in chunks if c.metadata.get('security_level') in allowed_levels]
    if not candidates: return []
    docs=[tokens(c.text) for c in candidates];query=set(tokens(question))
    average=sum(map(len,docs))/len(docs) or 1
    ranked=[]
    for chunk,terms in zip(candidates,docs):
        counts=Counter(terms);score=0
        for term in query:
            df=sum(term in d for d in docs)
            idf=math.log(1+(len(docs)-df+0.5)/(df+0.5))
            tf=counts[term]
            score+=idf*tf*2.2/(tf+1.2*(0.25+0.75*len(terms)/average))
        if score>0: ranked.append((score,chunk))
    ranked.sort(key=lambda x:(-x[0],x[1].chunk_id))
    return [RetrievedChunk(c.chunk_id,c.source_id,c.text,c.metadata,c.start_char,c.end_char,score/(score+1),i+1) for i,(score,c) in enumerate(ranked[:k])]
