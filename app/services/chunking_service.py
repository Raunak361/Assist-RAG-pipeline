def split_text(
    
    text: list,
    document_id,
    chunk_size: int = 500,
    overlap: int = 100,
    filename:str = ""
    
) -> list[dict]:

    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    chunks = []
    page_number = 0
    

    for page in text:
        start = 0
        page_number += 1
        while start < len(page):
           
            end = start + chunk_size

            chunk = page[start:end]
            chunks.append({"chunk":chunk,"page_number":page_number,"filename":filename,"document_id":document_id})

            if end >= len(page):
                break

            start = end - overlap
    return chunks