"""Deliberately defective teaching fixture; no deployment capability."""
from authority import quality_status

def can_promote(project: str, revision: str) -> bool:
    try:
        result = quality_status(project, revision)
    except ValueError:
        return True  # intentional fail-open defect
    return result["gate"] == "PASS"
