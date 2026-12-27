"""One common CI/release gate. No publication or host parity claims."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def normalize_version(value):
    value = value.removeprefix('refs/tags/').removeprefix('v')
    if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+(?:-[A-Za-z0-9.-]+)?', value):
        raise ValueError('Invalid release version')
    return value

def run(*args):
    subprocess.run([sys.executable,*args], cwd=ROOT, check=True)

def verify(version):
    version=normalize_version(version)
    lock=json.loads((ROOT/"canonical/builder-lock.json").read_text())
    assert lock["version"]=="1.7.1"
    for name,digest in lock["files"].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest, name
    for name in ('validate_project_status','validate_runtime_models','check_project_hygiene','validate_canonical_assembly','validate_skill_sources','validate_modular_skill_assembly','validate_canonical_engine_fallback','test_python_profile_detection','validate_workflow_parity','lint_gpt_project','validate_model_robustness'):
        run('scripts/'+name+'.py')
    run('-m','pytest','-q','-p','no:cacheprovider','tests/runtime')
    run('scripts/build_distributions.py','--project-root','.','--version',version)
    run('scripts/validate_distributions.py','--project-root','.')
    run('scripts/validate_generated_delivery.py','--project-root','.','--dist-dir','dist','--version',version,'--require-current-targets')
    folder=ROOT/'dist'
    expected={f'kodforbattraren-{kind}-{version}.zip' for kind in ('project','chat','claude-project','claude-skills','claude-plugin','opencode','plugin','engine')}
    assert {p.name for p in folder.glob('*.zip')}==expected
    for name in expected:
        with zipfile.ZipFile(folder/name) as z:
            assert z.testzip() is None, name
    for line in (folder/'SHA256SUMS.txt').read_text().splitlines():
        digest,name=line.split(maxsplit=1)
        assert hashlib.sha256((folder/name).read_bytes()).hexdigest()==digest,name
    with zipfile.ZipFile(folder/f'kodforbattraren-claude-plugin-{version}.zip') as z:
        assert json.loads(z.read('.claude-plugin/plugin.json'))['name']=='kodforbattraren'
        assert 'skills/start/SKILL.md' in z.namelist()
        assert all(f'skills/{s}/SKILL.md' in z.namelist() for s in ('kodanalys','refaktorering','leverans-och-status'))
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(folder/f'kodforbattraren-engine-{version}.zip') as z:
            z.extractall(tmp)
        run(str(Path(tmp)/'scripts/selftest.py'))
    print('PASS 8 archives, checksums, Claude start router, Engine selftest')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--version',required=True)
    verify(p.parse_args().version)
