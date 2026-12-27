from pathlib import Path
import sys
import yaml
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from verify_delivery import normalize_version

def test_normalize_release_tag():
    assert normalize_version('v1.2.3')=='1.2.3'
    assert normalize_version('refs/tags/v1.2.3')=='1.2.3'

@pytest.mark.parametrize('bad',['../bad','foo/bar','1.2.3;echo'])
def test_rejects_unsafe_version(bad):
    with pytest.raises(ValueError): normalize_version(bad)

def test_six_peer_runtimes():
    cfg=yaml.safe_load((ROOT/'gpt-project.yaml').read_text())
    assert set(cfg['build_system']['targets'])=={'project','chat','claude_project','claude_skills','claude_plugin','opencode','plugin'}
    assert cfg['runtime']['custom_gpt']['enabled'] is False
    assert cfg['build']['build_custom_gpt_zip'] is False

def test_plugin_scripts_are_explicit_and_exclude_ci():
    cfg=yaml.safe_load((ROOT/'gpt-project.yaml').read_text())
    scripts={p for d in cfg['skills']['definitions'] for p in d['scripts']}
    assert scripts==set(cfg['engine']['resources'])
    assert 'scripts/derive_next_step.py' in scripts
    assert 'scripts/zip_workspace.py' in scripts
    assert not {'scripts/build_distributions.py','scripts/verify_delivery.py'} & scripts
    assert all((ROOT/s).is_file() for s in scripts)
