"""Both workflows must use the same local gate and release only from published tags."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
ci=(root/'.github/workflows/ci.yml').read_text()
release=(root/'.github/workflows/release.yml').read_text()
for workflow in (ci,release):
    assert 'python scripts/verify_delivery.py --version' in workflow
    assert 'requirements-ci.txt' in workflow
    assert '1.6.26' not in workflow
assert 'github.event.release.tag_name' in release
assert 'types: [published]' in release
assert "if: github.event_name == 'release'" in release
assert 'gh release upload' in release
assert 'gh release upload' not in ci
print('PASS common CI/release gate')
