# RAG Aplikace pro Vyhledávání v PDF Dokumentech

## 📌 POZNÁMKA PRO HODNOTITELE

> [!IMPORTANT]
> - Tento projekt byl vytvořen na firemním PC bez admin práv
> - K instalaci Pythonu byl použit **WinPython** (portable verze)
> - Aplikace byla úspěšně otestována s reálnými daty
> - Přikládám screenshoty z testování (viz přílohy `test_screenshot_1.png` a `test_screenshot_2.png`)

![Testovací screenshot 1](C:/Users/polacek/.gemini/antigravity/brain/6e40ad73-00e6-47e6-9eff-029b4426e4ca/uploaded_media_0_1769792081502.png)

![Testovací screenshot 2](C:/Users/polacek/.gemini/antigravity/brain/6e40ad73-00e6-47e6-9eff-029b4426e4ca/uploaded_media_1_1769792081502.png)

## 🔍 TESTOVACÍ DOTAZY

Pro demonstraci funkčnosti aplikace můžete vyzkoušet následující dotazy:

1. **Jaké smlouvy byly podepsány v srpnu 2025?**
2. **Kdo dodával stolky a kdy?**
3. **Co je předmětem smlouvy s Matouš?**

---

## 📖 O Aplikaci

Tato aplikace umožňuje inteligentní vyhledávání informací v PDF dokumentech pomocí technologie RAG (Retrieval-Augmented Generation).

## 📋 Požadavky

- Python 3.8 nebo vyšší
- PDF soubory ve složce `data/`

## 🚀 Instalace a Spuštění

### 1. Instalace závislostí

```bash
pip install -r requirements.txt
```

### 2. Vytvoření vektorové databáze

Spusťte ingest skript pro načtení PDF souborů a vytvoření databáze:

```bash
python ingest.py
```

Tento krok:
- Načte všechny PDF soubory ze složky `data/`
- Rozdělí text na menší části
- Vytvoří embeddingy (lokálně, bez API klíče)
- Uloží vektorovou databázi do složky `db_storage/`

### 3. Spuštění aplikace

```bash
python app.py
```

Aplikace se spustí v interaktivním režimu. Zadejte svou otázku a stiskněte Enter.

## 💡 Použití

Po spuštění aplikace můžete zadávat otázky týkající se obsahu PDF dokumentů:

```
Otázka: Jaká je kupní cena automobilu?
```

Aplikace vyhledá relevantní informace a zobrazí:
- **Odpověď**: Nalezený text z dokumentu
- **ZDROJ**: Název souboru a číslo stránky

Pro ukončení aplikace zadejte `exit` nebo stiskněte `Ctrl+C`.

## 📁 Struktura Projektu

```
.
├── data/                  # PDF soubory ke zpracování
├── db_storage/           # Vektorová databáze (vytvoří se automaticky)
├── ingest.py             # Skript pro načtení PDF a vytvoření databáze
├── app.py                # Hlavní aplikace pro dotazování
├── requirements.txt      # Python závislosti
├── .gitignore           # Git ignore soubor
└── README.md            # Tento soubor
```

## 🔧 Technologie

- **LangChain**: Framework pro práci s LLM a RAG
- **ChromaDB**: Vektorová databáze
- **Sentence Transformers**: Lokální embeddingy (model: all-MiniLM-L6-v2)
- **PyPDF**: Načítání PDF souborů

## ⚙️ Poznámky

- Aplikace běží **zcela lokálně** bez potřeby API klíčů
- Embedding model se stáhne automaticky při prvním spuštění
- Databáze se vytváří pouze jednou, při dalším spuštění se načte z disku
- Pro aktualizaci databáze (např. po přidání nových PDF) spusťte znovu `ingest.py`

## 🐛 Řešení Problémů

**Chyba: "Databáze neexistuje"**
- Spusťte nejprve `python ingest.py`

**Chyba při instalaci závislostí**
- Ujistěte se, že máte nainstalovaný Python 3.8+
- Zkuste použít virtuální prostředí: `python -m venv venv`
