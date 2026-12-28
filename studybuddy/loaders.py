"""Document loaders for local study notes.

Supports PDFs (via pypdf) and plain-text files (.txt, .md).
Every Document carries `source` and `page` metadata where available.
"""

from pathlib import Path

from langchain_core.documents import Document
from pypdf import PdfReader

SUPPORTED_TEXT_EXTS = {".txt", ".md"}


def _load_pdf(path: Path) -> list[Document]:
    reader = PdfReader(str(path))
    docs = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            docs.append(
                Document(
                    page_content=text,
                    metadata={"source": path.name, "page": i},
                )
            )
    return docs


def _load_text(path: Path) -> list[Document]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    if not text.strip():
        return []
    return [
        Document(
            page_content=text,
            metadata={"source": path.name, "page": 1},
        )
    ]


def load_all(folder: str | Path = "data") -> list[Document]:
    """Load every supported file in `folder` into LangChain Documents."""
    folder = Path(folder)
    docs: list[Document] = []
    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue
        ext = path.suffix.lower()
        if ext == ".pdf":
            docs.extend(_load_pdf(path))
        elif ext in SUPPORTED_TEXT_EXTS:
            docs.extend(_load_text(path))
    return docs
