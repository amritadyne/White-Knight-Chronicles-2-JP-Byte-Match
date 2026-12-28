# try forms: go(addr, [src...], flags) ; '@' is the function name
import sys,difflib
from swd import *
import bat
from multiprocessing.pool import ThreadPool
def go(a,forms,fl=['-O2'],D=0,th=4,sym=None,out=None):
    T=bat.target(a); ERR.clear()
    def f(t):
        n,s=t; s=s.replace('@','fn_'+a); r=compf(sym or 'fn_'+a,n,s,fl); return (bat.sc(T,r[1]),n,len(r[1]),s,r[1]) if r!='x' else (9999,n,0,s,[])
    R=sorted(ThreadPool(th).map(f,list(enumerate(forms))),key=lambda r:r[:3]); print(a,len(T),[r[:3] for r in R[:6]],ERR[0][-400:] if ERR else '')
    if D:
        for l in list(difflib.unified_diff(T,R[0][4],lineterm='',n=1))[:D]: print('  ',l)
    if out: open(out,'w').write(R[0][3])
    return R[0]
