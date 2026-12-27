import json
from pathlib import Path

import pytest
from app import config
from app.db.seed import seed_db
from app.agent.graph import _dispatch_tool
from app.observability.tracer import ExecutionTracer
from app.services import library_service


@pytest.fixture()
def temp_db(tmp_path: Path, monkeypatch) -> Path:
    db_file = tmp_path / "test_agent_tools.db"
    pdf_dir = tmp_path / "pdfs"
    pdf_dir.mkdir()
    settings = config.get_settings()
    monkeypatch.setattr(settings, "database_path", str(db_file))
    monkeypatch.setattr(settings, "pdf_output_dir", str(pdf_dir))
    seed_db(db_file)
    return db_file


def test_list_my_loans_is_bound_to_active_member_session(temp_db: Path):
    library_service.borrow_book("2301001", "BK-001", db_path=temp_db)
    state = {"thread_id": "THR-LOANS", "nim": "2301001"}
    result, approval, pdf_url = _dispatch_tool(
        "list_my_loans",
        json.dumps({"nim": "2301003"}),
        state,
        ExecutionTracer("THR-LOANS"),
    )
    assert approval is None
    assert pdf_url is None
    assert [loan["nim"] for loan in result["loans"]] == ["2301001"]
