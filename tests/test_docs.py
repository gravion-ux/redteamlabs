from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def test_readme_lab_roles():
    t = (ROOT / "README.md").read_text()
    for s in ["8080", "8081", "8082", "Protector rules", "No-repeat"]:
        assert s in t
def test_operations_lessons():
    t = (ROOT / "docs" / "OPERATIONS.md").read_text()
    for s in ["memory_limit=512M", "active_plugins", "unzip -t", "WooCommerce", "renaming", "daemon-reload"]:
        assert s in t
