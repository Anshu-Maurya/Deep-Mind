from .loading.pdf_loader import load_pdfs

from .chunking.text_spliter import split_text

documents = load_pdfs()

all_chunks =[]
for text in documents:
    chunks = split_text(text)
    all_chunks.extend(chunks)
print('toal chunuks',len(all_chunks))

print("\nFirst chunk:")
print(all_chunks[0])