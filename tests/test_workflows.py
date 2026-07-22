import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / 'scripts'))
from verify_output import verify

def test_verify_missing(tmp_path):
    result=verify(tmp_path/'missing.gb')
    assert result['ok'] is False and result['exists'] is False
