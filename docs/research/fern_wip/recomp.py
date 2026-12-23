# recompile everything listed with -2 or -1 in IN, print score/fails: OUT
import sys,re,struct,collections,multiprocessing; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab, lift, permute as P
from lift import file_text
from pathlib import Path
from common import *
from check import compare, reloc_masks
def one(a):
    W=lab.W; lift.WHY=collections.Counter()
    try: r=lift.lift(a,struct.unpack(f'>{W["F"][a]//4}I',W['o'].read(a,W['F'][a])),W['ar'])
    except Exception as e: return a,None,'EXC '+repr(e)[:60]
    return (a,file_text([],r[2],[(a,r[0],r[1])]),'') if r else (a,None,next(iter(lift.WHY),'none'))
if __name__=='__main__':
    lim=int(sys.argv[3]); want=sys.argv[4].split(',')
    sel=[int(l[:8],16) for l in open(sys.argv[1]) if l.split()[2] in want and int(l.split()[1])<=lim]
    F=load_functions(); o=Original(); T={}; out=open(sys.argv[2],'w'); n=collections.Counter()
    with multiprocessing.Pool(4,initializer=lab.init) as p:
        for a,t,w in p.imap(one,sel,chunksize=8):
            if t is None: out.write(f'{a:08x} {F[a]} -1 {w}\n'); n['nolift']+=1
            else: T[Path(f'build/try/m/{a:08x}.cpp').resolve()]=t
    for p,r in P.compile_texts(T,{p:P.flags_at(int(p.stem,16)) for p in T}).items():
        a=int(p.stem,16)
        if isinstance(r,str):
            e=re.search(r'error: (.*)',r); out.write(f'{a:08x} {F[a]} -2 {e.group(1) if e else r[-100:]!r}\n'); n['nocompile']+=1; continue
        ob=Object(r)
        for nm,sec,st,sz in ob.functions():
            if nm==f'.fn_{a:08x}':
                fz,_=compare(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); out.write(f'{a:08x} {F[a]} {fz:.2f} \n'); n['MATCH' if fz>=100 else 'ok']+=1
    print(n)
