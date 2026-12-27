"""ltry.py LO HI MAXSIZE MX: lift every unmatched function in the range, then try callee return types (rt2.variants)"""
import sys,os,re,glob,struct,signal
sys.argv,av=[sys.argv[0]],sys.argv[1:]
import bat,rt2
from common import Original,load_functions
from lift import lift,arity_finder,file_text
S=os.environ['S']; LO,HI,MS,MX=int(av[0],16),int(av[1],16),int(av[2]),int(av[3])
os.makedirs(S+'/ltok',exist_ok=True)
FN=load_functions(); O=None
def init():
    global O,AF
    O=Original(); AF=arity_finder(O,FN)
class TO(Exception): pass
def al(*a): raise TO()
def go(a):
    try:
        signal.signal(signal.SIGALRM,al); signal.alarm(20)
        r=lift(a,struct.unpack('>%dI'%(FN[a]//4),O.read(a,FN[a])),AF)
        signal.alarm(0)
        if r is None: return a,-1,-1
        d,c,calls=r; src=file_text([],calls,[(a,d,c)])
        ad='%08x'%a; best=(999,None,None)
        for fl in ((['-O2'],) if a<0xa1ff20 else (['-O2'],['-O3']) if a<0xc80000 else (['-O3','-fno-strict-aliasing','-fno-exceptions'],['-O2','-fno-strict-aliasing','-fno-exceptions'])):
            b=bat.score(ad,[src],fl=fl,w=1)[0][0]
            if b==999: continue
            if b<best[0]: best=(b,src,fl)
        b,_,fl=best
        if b==999: return a,-2,-2
        if b==0 or b>MX: return a,b,b
        v=rt2.variants(src,120)
        if not v: return a,b,b
        s,_=bat.score(ad,v,fl=fl,w=1); m=min(s)
        if m<b: open(S+'/ltok/%s%s.cpp'%('' if m==0 else 'near_',ad),'w').write('// flags %s\n'%' '.join(fl)+v[s.index(m)])
        return a,b,m
    except TO: return a,-3,-3
    except Exception as e: return a,-4,repr(e)[:80]
if __name__=='__main__':
    from multiprocessing import Pool
    A=[a for a in FN if LO<=a<HI and FN[a]<=MS and '%08x'%a not in rt2.DONE]
    print(len(A),flush=True); from collections import Counter; C=Counter()
    with Pool(4,init) as p:
        for a,b,m in p.imap_unordered(go,A,chunksize=4):
            C['fail%s'%b if b<0 else 'zero' if b==0 else 'near' if b<=MX else 'far']+=1
            if b==-4: C[m]+=1
            elif m<b: print('%08x'%a,b,'->',m,flush=True)
    print(C)
