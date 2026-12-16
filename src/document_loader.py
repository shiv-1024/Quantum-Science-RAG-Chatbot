import os
from langchain_community.document_loaders import PyMuPDFLoader,PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path


def process_all_pdf(pdf_directory):
    all_documents = []
    pdf_dir = Path(pdf_directory)

    pdf_files = list(pdf_dir.glob('**/*.pdf'))

    print(f'Found {len(pdf_files)} pdf files')

    for pdf_file in pdf_files:
        print(f'\n Processing:{pdf_file.name}')

        try:
            loader = PyPDFLoader(pdf_file)
            document = loader.load()

            for doc in document:
                doc.metadata['source_file'] = pdf_file.name
                doc.metadata['file_type'] = 'pdf'
        
            all_documents.extend(document)

            print(f'Loaded {len(document)}')

        except Exception as e:
            print(f'Error {e}')
    print(f'Total Documents Loaded:{len(all_documents)}')
    
    return all_documents
    
