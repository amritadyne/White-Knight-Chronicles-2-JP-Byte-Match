"""rv2.py MIN MAX [ADDR...]: toggle the return type of extern callees void <-> int (greedy, register-blind score plus raw lines)."""
import sys,re,os; sys.path.insert(0,'tools/research/eh'); from nsc import *
from multiprocessing import Pool
lo,hi=int(sys.argv[1]),int(sys.argv[2]); A=sys.argv[3:]
R=re.compile(r'(?<![\w*])(void|int|u8|bool|u32) (fn_[0-9a-f]{8})\(')
def sites(t):
    i=t.find('#include "wkc2.h"'); out=[]
    for m in R.finditer(t,max(i,0)):
        e=t.find(')',m.end()); 
        if t[e+1:e+9].lstrip()[:1]==';' or t[e+1:e+9].lstrip().startswith(('throw','__asm')): 
            if m[1]=='void' or not re.search(r'[=(!<>&|?:,]\s*'+m[2]+r'\(|return '+m[2],t[i:]): out.append((m.start(1),m.end(1),m[1],m[2]))
    return out
def go(a):
    fn='build/heron/uk/%s.cpp'%a
    try: t=open(fn).read(); b=b0=ns(t)
    except Exception as e: return a,-1,-1
    if b in (0,999999) or not lo<=b<=hi: return a,b,b
    ch=True; n=0
    while ch and n<3:
        ch=False; n+=1
        for k in range(len(sites(t))):
            S=sites(t)
            if k>=len(S): break
            s,e,ty,f=S[k]; u=t[:s]+('int' if ty=='void' else 'void')+t[e:]
            try: v=ns(u)
            except Exception: continue
            if v<b: t=u; b=v; ch=True
    if b<b0: open(fn,'w').write(t)
    return a,b0,b
if __name__=='__main__':
    with Pool(int(os.environ.get('W','3'))) as p:
        for a,x,y in p.imap_unordered(go,A):
            if y<x: print(a,x,y,flush=True)
    print('done',flush=True)
