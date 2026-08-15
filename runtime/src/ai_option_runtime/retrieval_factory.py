"""Build the approved local retrieval pipeline for AGT-KNW-001."""

from collections.abc import Iterator
from hashlib import sha256
from pathlib import Path

from runtime.retrieval import HashingEmbedder, RetrievalPipeline
from runtime.vector_store import InMemoryVectorStore, VectorRecord


APPROVED_MASTER_FILES = (
    "Decision_Engine.md",
    "MASTER_FORMULAS.md",
    "MASTER_GLOSSARY.md",
    "MASTER_GREEKS.md",
    "MASTER_MARKET_MECHANICS.md",
    "MASTER_RISK.md",
    "MASTER_STRATEGIES.md",
    "MASTER_TRADING_CHECKLISTS.md",
    "MASTER_VOLATILITY.md",
    "PROFESSIONAL_RULES.md",
)


def _chunk_markdown(
    text: str,
    *,
    max_chars: int = 1_800,
) -> Iterator[str]:
    """Split Markdown into bounded paragraph groups."""

    current: list[str] = []
    current_size = 0

    for paragraph in text.split("\n\n"):
        paragraph = paragraph.strip()
        if not paragraph:
            continue

        if len(paragraph) > max_chars:
            if current:
                yield "\n\n".join(current)
                current = []
                current_size = 0

            for start in range(0, len(paragraph), max_chars):
                yield paragraph[start : start + max_chars]

            continue

        added_size = len(paragraph) + (2 if current else 0)

        if current and current_size + added_size > max_chars:
            yield "\n\n".join(current)
            current = [paragraph]
            current_size = len(paragraph)
        else:
            current.append(paragraph)
            current_size += added_size

    if current:
        yield "\n\n".join(current)


def build_retrieval_pipeline(
    tenant_id: str = "tenant-a",
) -> RetrievalPipeline:
    """Index approved master documents into the local vector store."""

    repository_root = Path(__file__).resolve().parents[3]
    master_directory = repository_root / "knowledge_base" / "master"

    if not master_directory.is_dir():
        raise FileNotFoundError(
            f"Knowledge directory not found: {master_directory}"
        )

    embedder = HashingEmbedder()
    store = InMemoryVectorStore()

    for filename in APPROVED_MASTER_FILES:
        document_path = master_directory / filename

        if not document_path.is_file():
            raise FileNotFoundError(
                f"Approved source is missing: {document_path}"
            )

        document = document_path.read_text(encoding="utf-8")

        for index, chunk in enumerate(_chunk_markdown(document), start=1):
            content_hash = sha256(chunk.encode("utf-8")).hexdigest()

            store.upsert(
                VectorRecord(
                    record_id=f"{document_path.stem.lower()}-{index:04d}",
                    tenant_id=tenant_id,
                    source_id=document_path.stem,
                    location=(
                        f"knowledge_base/master/{filename}"
                        f"#chunk-{index}"
                    ),
                    text=chunk,
                    vector=embedder.embed(chunk),
                    acl=frozenset({"education"}),
                    metadata={
                        "status": "approved",
                        "corpus": "master",
                        "manifest_id": "KNW-SRC-001",
                    },
                    content_hash=content_hash,
                    embedding_model_version=embedder.version,
                )
            )

    return RetrievalPipeline(
        store=store,
        embedder=embedder,
    )
