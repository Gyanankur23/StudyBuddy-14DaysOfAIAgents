"""Knowledge-base helpers: splitting, embeddings, and a persistent Chroma index."""

import json
import os
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "./chroma_db")
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def split_docs(
    docs: list[Document],
    chunk_size: int = 1000,
    chunk_overlap: int = 200,
) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)


def get_embeddings() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


def _index_is_empty(persist_dir: str) -> bool:
    return not os.path.isdir(persist_dir) or not os.listdir(persist_dir)


_SUPPORTED_EXTS = {".pdf", ".txt", ".md"}


def _data_manifest(folder: str | Path = "data") -> list[str]:
    """Fingerprint of the source files: name, size, mtime for each."""
    folder = Path(folder)
    if not folder.is_dir():
        return []
    entries = []
    for p in sorted(folder.iterdir()):
        if p.is_file() and p.suffix.lower() in _SUPPORTED_EXTS:
            st = p.stat()
            entries.append(f"{p.name}:{st.st_size}:{st.st_mtime_ns}")
    return entries


def _manifest_path(persist_dir: str) -> str:
    return os.path.join(persist_dir, "manifest.json")


def index_is_stale(persist_dir: str = PERSIST_DIR, folder: str = "data") -> bool:
    """True if `data/` changed since the index was built."""
    path = _manifest_path(persist_dir)
    if not os.path.isfile(path):
        return True
    try:
        stored = json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        return True
    return stored != _data_manifest(folder)


def ensure_index(persist_dir: str = PERSIST_DIR, folder: str = "data") -> Chroma:
    """Return a Chroma index, rebuilding it when missing or stale."""
    if index_size(persist_dir) == 0 or index_is_stale(persist_dir, folder):
        from .loaders import load_all

        return build_index(load_all(folder), persist_dir=persist_dir, force=True)
    return Chroma(
        persist_directory=persist_dir,
        embedding_function=get_embeddings(),
    )


def build_index(
    docs: list[Document] | None = None,
    persist_dir: str = PERSIST_DIR,
    force: bool = False,
) -> Chroma:
    """Build (or reuse) a persistent Chroma vector store.

    Idempotent: if `persist_dir` already contains an index it is loaded as-is
    unless `force=True`, in which case it is rebuilt from `docs`.
    """
    if not force and not _index_is_empty(persist_dir):
        return Chroma(
            persist_directory=persist_dir,
            embedding_function=get_embeddings(),
        )

    if docs is None:
        from .loaders import load_all

        docs = load_all("data")

    chunks = split_docs(docs)
    db = Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory=persist_dir,
    )
    os.makedirs(persist_dir, exist_ok=True)
    Path(_manifest_path(persist_dir)).write_text(
        json.dumps(_data_manifest("data")), encoding="utf-8"
    )
    return db


def index_size(persist_dir: str = PERSIST_DIR) -> int:
    """Number of documents in the persisted index (0 if missing/empty)."""
    try:
        db = Chroma(
            persist_directory=persist_dir,
            embedding_function=get_embeddings(),
        )
        return len(db.get(include=())["ids"])
    except Exception:
        return 0


def get_retriever(
    persist_dir: str = PERSIST_DIR,
    search_type: str = "similarity",
    k: int = 4,
):
    """Return a retriever over the persisted index.

    search_type can be "similarity" or "mmr" (Maximal Marginal Relevance).
    """
    db = Chroma(
        persist_directory=persist_dir,
        embedding_function=get_embeddings(),
    )
    kwargs = {"k": k}
    if search_type == "mmr":
        kwargs["fetch_k"] = k * 4
    return db.as_retriever(search_type=search_type, search_kwargs=kwargs)
