"""
Ingest script pro načtení PDF souborů a vytvoření vektorové databáze.
"""
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma

def main():
    print("=" * 60)
    print("RAG APLIKACE - INGEST SKRIPT")
    print("=" * 60)
    
    # 1. Načítání PDF souborů
    print("\n[1/4] Načítám PDF soubory ze složky ./data/...")
    loader = DirectoryLoader(
        "./data/",
        glob="**/*.pdf",
        loader_cls=PyPDFLoader,
        show_progress=True
    )
    documents = loader.load()
    print(f"✓ Načteno {len(documents)} stránek z PDF souborů")
    
    # 2. Rozdělení textu na části
    print("\n[2/4] Rozděluji text na menší části (chunks)...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = text_splitter.split_documents(documents)
    print(f"✓ Vytvořeno {len(chunks)} textových částí")
    
    # 3. Vytvoření embeddingů
    print("\n[3/4] Vytvářím embeddingy (lokálně, bez API key)...")
    embeddings = SentenceTransformerEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )
    print("✓ Embedding model načten")
    
    # 4. Uložení do vektorové databáze
    print("\n[4/4] Ukládám do vektorové databáze ChromaDB...")
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="./db_storage"
    )
    print(f"✓ Databáze uložena do složky ./db_storage")
    
    print("\n" + "=" * 60)
    print("HOTOVO! Databáze je připravena k použití.")
    print("Spusťte: python app.py")
    print("=" * 60)

if __name__ == "__main__":
    main()
