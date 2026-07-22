#!/usr/bin/env python3
"""Conservative subprocess wrapper: only executes explicitly supplied flags."""
import argparse, json, subprocess, sys
from pathlib import Path
from detect_snapgene import detect

def run(args, timeout=30):
    if not isinstance(args, list) or not all(isinstance(x, str) for x in args): raise TypeError('args must be a list of strings')
    r=subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    return {'args': args, 'returncode': r.returncode, 'stdout': r.stdout, 'stderr': r.stderr}

if __name__ == '__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--self-test', action='store_true'); ap.add_argument('--flag', nargs=argparse.REMAINDER); ns=ap.parse_args()
    if ns.self_test:
        d=detect(probe_cli=False); print(json.dumps({'ok': True, 'detection': d, 'note': 'Self-test skips launching SnapGene and executes no undocumented command.'}, indent=2, ensure_ascii=False)); sys.exit(0)
    if not ns.flag: ap.error('provide --self-test or --flag followed by a documented command')
    d=detect()
    if not d.get('installed'): print(json.dumps(d), file=sys.stderr); sys.exit(2)
    if not d.get('cli_help_usable'): print('SnapGene CLI is not verified; refusing to execute an undocumented command.', file=sys.stderr); sys.exit(3)
    result=run([d['path'], *ns.flag]); print(json.dumps(result, indent=2, ensure_ascii=False)); sys.exit(result['returncode'])
