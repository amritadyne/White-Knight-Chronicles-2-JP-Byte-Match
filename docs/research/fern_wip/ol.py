import os,bat,itertools,sys
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S']; h=open(S+'/inc/wkc2_olist.h').read()
def go(a,forms,verbose=1,hh=None,D=0):
    T=bat.target(a)
    def f(t):
        n,b=t; hx=hh or h; b0=b
        if isinstance(b,tuple): hx,b=b
        r=compf('fn_'+a,n,hx+'typedef OList<OItem> L; typedef OItem I;\n'+b.replace('@','fn_'+a),['-O2']); return (bat.sc(T,r[1]),n,b0,len(T),len(r[1]),r[1]) if r!='x' else (9999,n,b,0,0,ERR[-1][-300:])
    R=sorted(ThreadPool(4).map(f,list(enumerate(forms)))); print(a,[x[:2]+x[3:5] for x in R[:6]],(R[0][2][1] if isinstance(R[0][2],tuple) else R[0][2])[:230] , '' if R[0][0]<9999 else R[0][5]); 
    if D:
        import difflib
        for l in difflib.unified_diff(T,R[0][5],lineterm='',n=1): print('   ',l)
    return R[0]
v='extern void* vt_a[]; extern void* vt_b[]; extern void* vt_c[]; extern "C" void _ZdlPv(void*); '
