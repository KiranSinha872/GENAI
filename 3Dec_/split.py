from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import DEFAULT_PDF, load_pdf

def split_text(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    if isinstance(documents, str):
        return splitter.create_documents([documents])
    return splitter.split_documents(documents)

if __name__ == "__main__":
    chunks = split_text(load_pdf(DEFAULT_PDF))
    print(len(chunks))
    print(chunks[:2])
