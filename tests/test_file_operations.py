import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / 'scripts'))
from file_operations import read, write, add_feature, restriction, primer_sites, digest_fragments

ROOT=Path(__file__).parent/'fixtures'

def test_fasta_roundtrip(tmp_path):
    rec,_=read(ROOT/'linear.fasta'); out=write(rec,tmp_path/'copy.gb','genbank')
    reread,_=read(out); assert str(reread.seq)==str(rec.seq); assert len(reread)==len(rec)

def test_add_feature_roundtrip(tmp_path):
    out=add_feature(ROOT/'plasmid.gb',tmp_path/'annotated.gb','new_feature','CDS',2,10,-1)
    rec,_=read(out); f=rec.features[-1]; assert f.type=='CDS'; assert f.location.start==2; assert f.location.end==10; assert f.location.strand==-1

def test_restriction_and_digest():
    result=restriction(ROOT/'plasmid.gb',['EcoRI','BamHI'])
    assert result['sites']['EcoRI']==[29]; assert result['sites']['BamHI']==[22]
    assert sorted(digest_fragments(46,[22,29],circular=True))==[7,39]

def test_primer_sites():
    result=primer_sites(ROOT/'linear.fasta','ATGCGT','AATT')
    assert result['forward']==[1]; assert result['reverse']==[29]
