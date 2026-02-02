from pathlib import Path
from opsarch.validate.yaml_validator import validate_policies


def test_validate_policies_pass(tmp_path: Path):
    # point to the policies folder in the repo (navigate from tools/tests/ up to repo root)
    repo_root = Path(__file__).resolve().parents[2].parent
    policies_dir = repo_root / "policies"
    assert policies_dir.exists(), f"Policies dir not found: {policies_dir}"
    assert validate_policies(policies_dir) is True
