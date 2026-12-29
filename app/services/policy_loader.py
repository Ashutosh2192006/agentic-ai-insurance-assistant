from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
POLICY_FOLDER = PROJECT_ROOT / "data" / "sample_policies"


def load_policy_documents() -> list[dict]:
    """Load all text-based policy documents."""

    documents = []

    for file_path in POLICY_FOLDER.glob("*.txt"):
        content = file_path.read_text(encoding="utf-8")

        documents.append({
            "source": file_path.name,
            "content": content
        })

    return documents
