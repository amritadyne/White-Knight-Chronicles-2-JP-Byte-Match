# lib.py CONF.py: compile a library's sources (CONF: FILES, DIRS, DEFS, FLAGS, RANGES, TAG) into sqc-style pickle for sqm.py/sqd.py
import sys,subprocess,pickle,concurrent.futures as cf; sys.path.insert(0,'tools'); from pathlib import Path
S=Path('/tmp/claude-0/s/551377546439/scratchpad'); C={}; exec(open(sys.argv[1]).read(),C); T=Path('tools/ppu-gcc').resolve(); O=S/'libo'/C['TAG']; O.mkdir(parents=True,exist_ok=True)
import subprocess; drv=[l for l in open('tools/check.py') if '$0' in l and 'one' in l]
G=str(next((T/'bin').glob('*-gcc'),None) or next((T/'bin').glob('*g++')))
def one(p):
    p=Path(p); o=O/(p.name+'.o'); r=subprocess.run([G,f'-B{T}/libexec/gcc/ppu-lv2/4.1.1/',f'-B{T}/bin/ppu-lv2-','-nostdinc',*C['FLAGS'],*[f'-I{d}' for d in C['DIRS']],*[f'-D{d}' for d in C['DEFS']],'-c',str(p),'-o',str(o)],capture_output=True,text=True)
    return p.stem,(o.read_bytes() if r.returncode==0 else r.stderr)
R={}
with cf.ThreadPoolExecutor(2) as ex:
    for n,x in ex.map(one,C['FILES']): R[n]=x
for n,x in R.items():
    if isinstance(x,str): print(n,[l[-130:] for l in x.split('\n') if 'rror' in l][:3])
pickle.dump(({},R,{}),open(S/f"lib_{C['TAG']}.pkl",'wb')); print(sum(not isinstance(x,str) for x in R.values()),'of',len(R),'compiled')
