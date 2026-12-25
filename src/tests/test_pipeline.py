
from src.reconciliation import reconcile_rows


def test_reconciliation_pass():
    result = reconcile_rows(
        total_rows=100,
        used_rows=80,
        set_aside_rows=10,
        exception_rows=10
    )

    assert result["status"] == "PASS"


def test_reconciliation_fail():
    result = reconcile_rows(
        total_rows=100,
        used_rows=80,
        set_aside_rows=10,
        exception_rows=5
    )

    assert result["status"] == "FAIL"
    
