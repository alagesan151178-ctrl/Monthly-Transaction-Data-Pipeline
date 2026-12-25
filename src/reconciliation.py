
def reconcile_rows(total_rows, used_rows, set_aside_rows, exception_rows):
    """
    Verify that every loaded row is accounted for.
    """

    accounted_rows = (
        used_rows + set_aside_rows + exception_rows
    )

    result = {
        "total_rows": total_rows,
        "accounted_rows": accounted_rows,
        "difference": total_rows - accounted_rows,
        "status": "PASS" if total_rows == accounted_rows else "FAIL"
    }

    return result


if __name__ == "__main__":
    print("HarvestIQ reconciliation module ready!")
  
