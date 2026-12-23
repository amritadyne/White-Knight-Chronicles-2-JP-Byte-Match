# lift every unmatched function, compile alone, report failures and scores: OUT lines addr size score|reason
import sys,struct,os,re,json,collections,multiprocessing
sys.path.insert(0,'tools')
import lift, permute as P
from lift import file_text, arity_finder
from pathlib import Path
from common import *
from check import compare, reloc_masks
W={}
def init():
    W['o']=Original();W['F']=load_functions();W['ar']=arity_finder(W['o'],W['F'])
def one(a):
    F=W['F'];lift.WHY=collections.Counter()
    try: r=lift.lift(a,struct.unpack(f'>{F[a]//4}I',W['o'].read(a,F[a])),W['ar'])
    except Exception as e: return a,None,'exc '+repr(e)[:60]
    if not r: return a,None,next(iter(lift.WHY),'none')
    return a,file_text([],r[2],[(a,r[0],r[1])]),''
if __name__=='__main__':
    F=load_functions()
    rep=json.load(open('progress/report.json'))
    done={int(f['metadata']['virtualAddress']) for u in rep['units'] for f in u.get('functions',[]) if f.get('fuzzyMatchPercent',0)>=100}
    lo,hi=int(sys.argv[2]),int(sys.argv[3])
    todo=[a for a in F if a not in done and lo<F[a]<=hi and F[a]//4<=lift.MAX_WORDS]
    out=open(sys.argv[1],'w'); T={}
    with multiprocessing.Pool(4,initializer=init) as p:
        for a,t,w in p.imap(one,todo,chunksize=16):
            if t is None: out.write(f'{a:08x} {F[a]} -1 {w}\n')
            else: T[Path(f'build/try/m/{a:08x}.cpp').resolve()]=t
    res=P.compile_texts(T,{}) if False else P.compile_texts(T,{p:P.flags_at(int(p.stem,16)) for p in T})
    o=Original()
    for p,r in res.items():
        a=int(p.stem,16)
        if isinstance(r,str):
            e=re.search(r'error: (.*)',r); out.write(f'{a:08x} {F[a]} -2 {e.group(1) if e else r[-100:]!r}\n'); continue
        ob=Object(r)
        for n,sec,st,sz in ob.functions():
            if n==f'.fn_{a:08x}':
                fz,_=compare(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); out.write(f'{a:08x} {F[a]} {fz:.2f} \n')
