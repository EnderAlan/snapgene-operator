import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).parents[1]

def test_cli_self_test():
    p=subprocess.run([sys.executable,str(ROOT/'scripts/snapgene_cli.py'),'--self-test'],capture_output=True,text=True)
    assert p.returncode==0; assert json.loads(p.stdout)['ok'] is True

def test_gui_dry_run():
    p=subprocess.run([sys.executable,str(ROOT/'scripts/gui_operator.py'),'--dry-run','--operation','open','--input',str(ROOT/'tests/fixtures/linear.fasta')],capture_output=True,text=True)
    assert p.returncode==0; assert json.loads(p.stdout)['dry_run'] is True
