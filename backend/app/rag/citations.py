def format_context(items:list[dict])->tuple[str,list[dict]]:
    citations=[]; blocks=[]
    for i,item in enumerate(items,1):
        citations.append({"id":i,"source":item['filename'],"score":item['score']})
        blocks.append(f"[Source {i}: {item['filename']}]\n{item['text']}")
    return '\n\n'.join(blocks),citations
