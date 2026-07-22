#!/usr/bin/env python3
"""Deterministic FASTA/GenBank sequence operations; never writes .dna."""
import argparse, json, shutil, tempfile
from pathlib import Path
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqFeature import SeqFeature, FeatureLocation
from Bio.Restriction import RestrictionBatch, Analysis, Restriction_Dictionary

def read(path):
    p=Path(path); fmt='genbank' if p.suffix.lower() in ('.gb','.gbk','.genbank') else 'fasta'
    if p.suffix.lower()=='.dna': raise ValueError('SnapGene .dna is proprietary; export to GenBank/FASTA first')
    rec=SeqIO.read(str(p), fmt); return rec, fmt

def write(rec, path, fmt=None, overwrite=False):
    p=Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists() and not overwrite: raise FileExistsError(f'refusing to overwrite {p}')
    fmt=fmt or ('genbank' if p.suffix.lower() in ('.gb','.gbk','.genbank') else 'fasta')
    if fmt=='genbank' and not rec.annotations.get('molecule_type'): rec.annotations['molecule_type']='DNA'
    SeqIO.write(rec, str(p), fmt)
    check,_=read(p)
    if str(check.seq).upper()!=str(rec.seq).upper(): raise IOError('written sequence failed read-back validation')
    return p.resolve()

def add_feature(input_path, output_path, name, ftype, start, end, strand=1):
    rec,_=read(input_path); start=int(start); end=int(end)
    if start<0 or end<=start or end>len(rec): raise ValueError('feature coordinates must be 0-based half-open within sequence')
    f=SeqFeature(FeatureLocation(start,end,strand=strand), type=ftype, qualifiers={'label':[name], 'ApEinfo_fwdcolor':['#4F81BD']})
    rec.features.append(f); return write(rec, output_path, 'genbank')

def restriction(input_path, enzymes):
    rec,_=read(input_path); resolved=[]
    for name in enzymes:
        if name not in Restriction_Dictionary.rest_dict: raise ValueError(f'unknown Biopython restriction enzyme: {name}')
        from Bio.Restriction import __dict__ as restriction_namespace
        resolved.append(restriction_namespace[name])
    batch=RestrictionBatch(resolved); sites=Analysis(batch, rec.seq, linear=rec.annotations.get('topology')!='circular').full()
    return {'length':len(rec), 'topology':rec.annotations.get('topology','linear'), 'sites':{str(e):[int(x) for x in pos] for e,pos in sites.items()}}

def primer_sites(input_path, forward, reverse):
    rec,_=read(input_path); s=str(rec.seq).upper(); f=str(forward).upper(); r=str(Seq(reverse).reverse_complement()).upper()
    return {'forward': [i+1 for i in range(len(s)-len(f)+1) if s[i:i+len(f)]==f], 'reverse': [i+1 for i in range(len(s)-len(r)+1) if s[i:i+len(r)]==r], 'reverse_binding_sequence':r}

def digest_fragments(length, positions, circular=False):
    pos=sorted(set(int(x) for x in positions))
    if not pos: return [length]
    if circular: return [b-a for a,b in zip(pos,pos[1:]+[pos[0]+length])]
    return [pos[0]]+[b-a for a,b in zip(pos,pos[1:])]+[length-pos[-1]]

if __name__=='__main__':
    ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest='cmd',required=True)
    x=sub.add_parser('convert'); x.add_argument('input'); x.add_argument('output')
    x=sub.add_parser('feature'); x.add_argument('input'); x.add_argument('output'); x.add_argument('--name',required=True); x.add_argument('--type',default='misc_feature'); x.add_argument('--start',required=True,type=int); x.add_argument('--end',required=True,type=int); x.add_argument('--strand',default=1,type=int)
    x=sub.add_parser('digest'); x.add_argument('input'); x.add_argument('enzymes',nargs='+')
    ns=ap.parse_args()
    if ns.cmd=='convert': rec,_=read(ns.input); print(write(rec,ns.output))
    elif ns.cmd=='feature': print(add_feature(ns.input,ns.output,ns.name,ns.type,ns.start,ns.end,ns.strand))
    else: print(json.dumps(restriction(ns.input, ns.enzymes),indent=2))
