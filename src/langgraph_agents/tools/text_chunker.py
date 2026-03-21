def chunk_text(text: str, max_chars: int = 200) -> list[str]:
    words, chunks, cur = (text or '').split(), [], []
    for w in words:
        if cur and sum(len(x) + 1 for x in cur) + len(w) > max_chars:
            chunks.append(' '.join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        chunks.append(' '.join(cur))
    return chunks
