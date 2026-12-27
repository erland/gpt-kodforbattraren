from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[2]

def test_opencode_is_workspace_first_and_enabled():
    cfg=yaml.safe_load((ROOT/'gpt-project.yaml').read_text())
    assert cfg['runtime']['opencode']['enabled']
    assert cfg['runtime']['opencode']['mode']=='opencode_workspace'
    assert cfg['build']['build_opencode_zip']

def test_no_implicit_promotion_to_runtime_tools():
    cfg=yaml.safe_load((ROOT/'gpt-project.yaml').read_text())
    assert cfg['tools']['tools']==[]
    assert len(cfg['skills']['definitions'])==3
