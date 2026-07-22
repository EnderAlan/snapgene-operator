#!/usr/bin/env python3
import argparse, json
from pathlib import Path
from file_operations import read
def verify(path, expected_length=None, expected_features=None):
    p=Path(path); out={'exists':p.exists(),'nonempty':p.exists() and p.stat().st_size>0,'path':str(p.resolve())}
    if out['nonempty']:
        rec,_=read(p); out.update({'length':len(rec),'features':len(rec.features),'topology':rec.annotations.get('topology','linear')})
        if expected_length is not None: out['length_ok']=len(rec)==expected_length
        if expected_features is not None: out['features_ok']=len(rec.features)==expected_features
    out['ok']=all(v for k,v in out.items() if k.endswith('_ok')) and out['exists'] and out['nonempty']
    return out
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('path'); ap.add_argument('--length',type=int); ap.add_argument('--features',type=int); ns=ap.parse_args(); print(json.dumps(verify(ns.path,ns.length,ns.features),indent=2,ensure_ascii=False))
