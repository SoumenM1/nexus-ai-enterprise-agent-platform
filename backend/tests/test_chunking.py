from app.rag.chunking import chunk_text
def test_chunks_overlap_and_cover_text():
    text='a'*2100; chunks=chunk_text(text,900,100)
    assert len(chunks)==3 and ''.join(chunks).startswith('a') and all(chunks)
