import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_corpus_integrity():
    manifest = json.loads((ROOT / "data/corpus_manifest.json").read_text(encoding="utf-8"))
    docs = manifest["documents"]
    assert len(docs) == 40
    assert Counter(d["department"] for d in docs) == {
        "hr": 10, "it": 8, "security": 7, "finance": 6, "benefits": 5, "operations": 4
    }
    by_id = {d["document_id"]: d for d in docs}
    assert len(by_id) == len(docs)
    assert len({d["path"] for d in docs}) == len(docs)
    paths = {str(p.relative_to(ROOT).as_posix()) for p in (ROOT / "data/raw").glob("*/*.md")}
    assert paths == {d["path"] for d in docs}
    all_sections = set()
    for d in docs:
        content = (ROOT / d["path"]).read_text(encoding="utf-8")
        empty, metadata, body = content.split("---\n", 2)
        assert empty == ""
        assert json.loads(metadata) == {k: v for k, v in d.items() if k not in {"path", "section_ids"}}
        assert d["synthetic"] is True
        assert d["classification"] in {"internal", "restricted"}
        assert d["status"] in {"current", "superseded"}
        date.fromisoformat(d["effective_date"])
        headings = re.findall(r"^## (.+)$", body, re.M)
        assert headings == d["section_ids"]
        assert headings == [d["document_id"] + ":" + s for s in ("scope", "policy", "exceptions", "procedure")]
        assert not all_sections.intersection(headings)
        all_sections.update(headings)
        if d["status"] == "superseded":
            successor = by_id[d["superseded_by"]]
            assert successor["status"] == "current"
            assert successor["department"] == d["department"]
            assert successor["effective_date"] > d["effective_date"]
        else:
            assert d["superseded_by"] is None
    assert len(all_sections) == 160

def test_intentional_policy_conflict():
    old = (ROOT / "data/raw/hr/leave_2024.md").read_text(encoding="utf-8")
    current = (ROOT / "data/raw/hr/leave_2026.md").read_text(encoding="utf-8")
    probation = (ROOT / "data/raw/hr/probation.md").read_text(encoding="utf-8")
    assert "18 days" in old and "24 days" in current
    assert "10 unused annual leave days" in current
    assert "cannot carry forward annual leave" in current
    assert "cannot be carried forward" in probation
