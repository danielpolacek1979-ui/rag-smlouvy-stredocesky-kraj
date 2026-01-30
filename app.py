"""
RAG aplikace - dotazovací rozhraní pro vyhledávání v PDF dokumentech.
"""
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
import os

def main():
    print("=" * 60)
    print("RAG APLIKACE - DOTAZOVACÍ ROZHRANÍ")
    print("=" * 60)
    
    # Kontrola existence databáze
    if not os.path.exists("./db_storage"):
        print("\n❌ CHYBA: Databáze neexistuje!")
        print("Nejprve spusťte: python ingest.py")
        return
    
    # Načtení embeddings (stejný model jako při ingestu)
    print("\nNačítám embedding model...")
    embeddings = SentenceTransformerEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )
    
    # Načtení vektorové databáze
    print("Načítám vektorovou databázi...")
    vectordb = Chroma(
        persist_directory="./db_storage",
        embedding_function=embeddings
    )
    
    print("✓ Databáze načtena a připravena k dotazům")
    print("\n" + "=" * 60)
    print("Zadejte svou otázku (nebo 'exit' pro ukončení)")
    print("=" * 60 + "\n")
    
    # Hlavní smyčka pro dotazy
    while True:
        try:
            query = input("Otázka: ").strip()
            
            if query.lower() in ['exit', 'quit', 'konec']:
                print("\nDěkuji za použití aplikace. Nashledanou!")
                break
            
            if not query:
                continue
            
            # Vyhledání relevantních dokumentů
            results = vectordb.similarity_search(query, k=3)
            
            if not results:
                print("Odpověď: Nenalezeny žádné relevantní informace.\n")
                continue
            
            # Zobrazení nejlepší odpovědi
            best_result = results[0]
            answer = best_result.page_content
            
            # Získání názvu souboru ze zdroje
            source_path = best_result.metadata.get('source', 'Neznámý zdroj')
            source_file = os.path.basename(source_path)
            page_number = best_result.metadata.get('page', 'N/A')
            
            print(f"\nOdpověď: {answer}")
            print(f"ZDROJ: {source_file} (strana {page_number})\n")
            
        except KeyboardInterrupt:
            print("\n\nAplikace ukončena uživatelem. Nashledanou!")
            break
        except Exception as e:
            print(f"\n❌ Chyba: {e}\n")

if __name__ == "__main__":
    main()
