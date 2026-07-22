#!/usr/bin/env python3
"""Accessibility-oriented plan generator; actual clicks are intentionally not automatic."""
import argparse, json, platform
from pathlib import Path
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--dry-run',action='store_true'); ap.add_argument('--operation',default='open'); ap.add_argument('--input'); ap.add_argument('--output'); ns=ap.parse_args()
    if not ns.dry_run: ap.error('GUI execution is not enabled; use --dry-run to review an accessibility plan')
    print(json.dumps({'dry_run':True,'platform':platform.system(),'accessibility_required':platform.system()=='Darwin','steps':[f'locate SnapGene window by title for {ns.operation}',f'open input {str(Path(ns.input).resolve()) if ns.input else None}', 'verify dialog title and target path', 'stop before overwrite/license/login/unknown dialog'], 'output':str(Path(ns.output).resolve()) if ns.output else None},indent=2,ensure_ascii=False))
