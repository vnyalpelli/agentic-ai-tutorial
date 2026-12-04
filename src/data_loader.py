from pathlib import Path
from typing import List, Any
from langchain_community.document_loaders import PyPDFLoader, TextLoader, CSVLoader
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders.excel import UnstructuredExcelLoader
from langchain_community.document_loaders import JSONLoader
from langchain_community.document_loaders import DirectoryLoader

## Load the documents and chunk them
def load_all_documents(data_dir: str) -> List[Any]:
    """
    Load all suported files form the data directory and convert to LAnchain document structure
    Suppprt: PDF, TXT, CSV, Excel, Word, JSON
    """

    # Use project root data folder
    data_path = Path(data_dir).resolve()
    print(f"[DEBUG] Data path: {data_path}")
    documents = []

    # PDF files
    pdf_files = list(data_path.glob('**/*.pdf'))
    print(f"[DEBUG] found {len(pdf_files)} PDF files: {[str(f) for f in pdf_files]}")
    
    for pdf_file in pdf_files:
        print(f"[DEBUG] Loading PDF: {pdf_file}")
        try:
            loader = PyPDFLoader(str(pdf_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} PDF docs from {pdf_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load pdf file {pdf_file}: {e}")

    # Text files
    txt_files = list(data_path.glob('**/*.txt'))
    print(f"[DEBUG] found {len(txt_files)} TXT files: {[str(f) for f in txt_files]}")
    for txt_file in txt_files:
        print(f"[DEBUG] Loading TXT: {txt_file}")
        try:
            loader = TextLoader(str(txt_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} TXT docs from {txt_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load TXT file {txt_file}: {e}")
    
    # CSV files
    csv_files = list(data_path.glob('**/*.csv'))
    print(f"[DEBUG] found {len(csv_files)} CSV files: {[str(f) for f in csv_files]}")
    for csv_file in csv_files:
        print(f"[DEBUG] Loading CSV: {csv_file}")
        try:
            loader = CSVLoader(str(csv_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} CSV docs from {csv_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load CSV file {csv_file}: {e}")

    # Excel files
    excel_files = list(data_path.glob('**/*.xlsx'))
    print(f"[DEBUG] found {len(excel_files)} Excel files: {[str(f) for f in excel_files]}")
    for excel_file in excel_files:
        print(f"[DEBUG] Loading Excel: {excel_file}")
        try:
            loader = UnstructuredExcelLoader(str(excel_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} Excel docs from {excel_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load Excel file {excel_file}: {e}")

    # Word files
    word_files = list(data_path.glob('**/*.docx')) 
    print(f"[DEBUG] found {len(word_files)} Word files: {[str(f) for f in word_files]}")
    for word_file in word_files:
        print(f"[DEBUG] Loading Word: {word_file}")
        try:
            loader = Docx2txtLoader(str(word_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} Word docs from {word_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load Word file {word_file}: {e}")
    
    # JSON files
    json_files = list(data_path.glob('**/*.json'))
    print(f"[DEBUG] found {len(json_files)} JSON files: {[str(f) for f in json_files]}")
    for json_file in json_files:
        print(f"[DEBUG] Loading JSON: {json_file}")
        try:
            #loader = JSONLoader(str(json_file))
            loader = JSONLoader(
                    file_path=str(json_file),
                    jq_schema=".",
                    text_content=False
                )
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} JSON docs from {json_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load JSON file {json_file}: {e}")

    return documents

#print(load_all_documents('C:/Users/ajayd/OneDrive/Documents/Antigravity/LangChainProject/ragtutorial/resources'))