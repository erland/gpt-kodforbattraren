"""Integrity and functional smoke tests for the optional portable runtime helpers."""
import hashlib
import json
from pathlib import Path
import tempfile
import zipfile
import yaml
from interpret_progress_command import classify
from github_pr_decision import decide
root = Path(__file__).resolve().parents[1]
manifest = root / 'engine-package.json'
if not manifest.is_file():
    raise SystemExit('Extracted Engine package required')
data = json.loads(manifest.read_text())
assert data['engine_id'] == 'kodforbattraren'
for name, digest in data['files'].items():
    path=(root/name).resolve()
    assert path.is_relative_to(root) and hashlib.sha256(path.read_bytes()).hexdigest()==digest, name
    if path.suffix=='.py': compile(path.read_bytes(), str(path), 'exec')
assert classify('Gör nästa steg') == 'execute_next_step'
assert classify('visa status') == 'show_status'
assert decide({'active_pr_state':'merged'}) == 'create_new_pr_after_merge'
assert decide({'relevant_base_change':True}) == 'reanalysis_required'
print('PASS Engine integrity, progress routing and GitHub decision smoke tests')
