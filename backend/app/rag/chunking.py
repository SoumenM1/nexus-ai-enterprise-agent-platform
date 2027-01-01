def chunk_text(text:str,size:int=900,overlap:int=120)->list[str]:
    text=' '.join(text.split()); out=[]; start=0
    while start<len(text):
        end=min(len(text),start+size); out.append(text[start:end])
        if end==len(text): break
        start=max(start+1,end-overlap)
    return out
