class TextChunker:
    def __init__(self, text: str):
        self.text = text

    def chunk_text(self, chunk_size: int = 1000, chunk_overlap: int = 200) -> list[str]:
        return [self.text[i : i + chunk_size] for i in range(0, len(self.text), chunk_size - chunk_overlap)]

    def chunk_text_by_sentences(self, chunk_size: int = 10, chunk_overlap: int = 2) -> list[str]:
        sentences = self.text.split(".")
        chunks = []
        for i in range(0, len(sentences), chunk_size - chunk_overlap):
            chunk = " ".join(sentences[i : i + chunk_size])
            chunks.append(chunk)
        return chunks

    def chunk_text_by_paragraphs(self, chunk_size: int = 10, chunk_overlap: int = 2) -> list[str]:
        paragraphs = self.text.split("\n\n")
        chunks = []
        for i in range(0, len(paragraphs), chunk_size - chunk_overlap):
            chunk = "\n\n".join(paragraphs[i : i + chunk_size])
            chunks.append(chunk)
        return chunks

    def chunk_text_by_word_safe(self, chunk_size: int = 10, chunk_overlap: int = 2) -> list[str]:
        chunks = []
        i = 0
        text_len = len(self.text)

        while i < text_len:
            # 1. Define the initial end point
            end = i + chunk_size
            
            # 2. If we aren't at the very end of the text, 
            # find the nearest space to the left
            if end < text_len:
                # rfind looks for the last occurrence of a string in a range
                space_index = self.text.rfind(' ', i, end)
                if space_index != -1:
                    end = space_index

            # 3. Extract the chunk
            chunk = self.text[i:end].strip()
            chunks.append(chunk)
            
            # 4. Move i forward, accounting for overlap
            # We move to the end of the chunk, then back up by the overlap
            i = end - chunk_overlap