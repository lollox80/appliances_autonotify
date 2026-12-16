"""The README's links into the repository, which GitHub follows from its root"""

import re
from pathlib import Path

ROOT = Path(__file__).parents[1]
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def test_readme_links_to_files_are_there() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    missing = [link for link in LINK.findall(readme) if "://" not in link and not (ROOT / link).exists()]
    assert not missing
