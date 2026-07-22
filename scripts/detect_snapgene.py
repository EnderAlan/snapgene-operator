#!/usr/bin/env python3
"""Detect SnapGene without assuming undocumented CLI flags."""
import argparse, json, os, plistlib, shutil, subprocess, sys
from pathlib import Path

def candidates():
    env = os.environ.get('SNAPGENE_PATH')
    if env: yield Path(env)
    for p in ('/Applications/SnapGene.app/Contents/MacOS/SnapGene', '/Applications/SnapGene Viewer.app/Contents/MacOS/SnapGene', shutil.which('snapgene') or ''):
        if p: yield Path(p)

def probe(path, flag, timeout=3):
    try:
        r = subprocess.run([str(path), flag], capture_output=True, text=True, timeout=timeout)
        return {'flag': flag, 'returned': True, 'returncode': r.returncode, 'stdout': r.stdout[:1000], 'stderr': r.stderr[:1000]}
    except subprocess.TimeoutExpired:
        return {'flag': flag, 'returned': False, 'timeout_seconds': timeout, 'stdout': '', 'stderr': ''}
    except OSError as e:
        return {'flag': flag, 'returned': False, 'error': str(e)}

def detect(probe_cli=True):
    seen=set()
    for path in candidates():
        path=path.expanduser()
        if str(path) in seen or not path.exists(): continue
        seen.add(str(path))
        app = path.parents[2] if path.name == 'SnapGene' and path.parent.name == 'MacOS' else None
        version=None
        if app and (app/'Contents/Info.plist').exists():
            try:
                with open(app/'Contents/Info.plist','rb') as f: version=plistlib.load(f).get('CFBundleShortVersionString')
            except Exception: pass
        probes=[probe(path, x) for x in ('--help','--about')] if probe_cli else []
        usable=any(p.get('returned') and (p.get('stdout') or p.get('stderr')) for p in probes)
        return {'installed': True, 'path': str(path.resolve()), 'version': version, 'cli_help_usable': usable, 'probes': probes}
    return {'installed': False, 'error': 'SnapGene executable not found; set SNAPGENE_PATH to override detection.'}

if __name__ == '__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--json', action='store_true'); ap.add_argument('--no-probe', action='store_true'); args=ap.parse_args()
    result=detect(not args.no_probe); print(json.dumps(result, indent=2, ensure_ascii=False))
    sys.exit(0 if result.get('installed') else 1)
