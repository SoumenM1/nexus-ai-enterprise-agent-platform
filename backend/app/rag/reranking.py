# Baseline vector similarity ranking is performed in retrieval.py. Plug a cross-encoder here for larger corpora.
def rerank(items:list[dict])->list[dict]: return sorted(items,key=lambda x:x.get('score',0),reverse=True)
