import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path

from src.document_loader import process_all_pdf


all_pdf_documents = process_all_pdf('data')

def split_documents(documents,chunk_size = 1000,chunk_overlap = 200):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap,
        separators=['\n\n','\n',' ','']
    )
    split_docs = text_splitter.split_documents(documents)

    print(f'splits {len(documents)} into {len(split_docs)} chunks')

    if split_docs:
        print('\nExamble Content:')
        print(f'content : {split_docs[100].page_content[:200]}')
        print(f'Metadata: {split_docs[100].metadata}')

    return split_docs

chunks = split_documents(all_pdf_documents)

chunk_texts = [chunk.page_content for chunk in chunks]
print("Total chunks:", len(chunk_texts))
print(chunk_texts[0])
