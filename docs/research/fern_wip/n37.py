import os,re,swd,bat,itertools
from multiprocessing.pool import ThreadPool
S=os.environ['S']; fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
H=open(S+'/c9H.cpp').read().replace('#include "wkc2.h"\n','',1).replace('(void)(b + i); ','const char* p = b + i; ')
def f(a,ty): return 'extern "C" Is* fn_%s(Is* t, %s& out) { ri(t->s, out); return t; }\n'%(a,ty)
def g(t):
    a,ty,x,l=t
    q=swd.compf('fn_'+a,abs(hash(x+a+ty))%9999999,x+f(a,ty),fl); return (bat.sc(bat.target(a),q[1]) if q!='x' else 9999,a,ty,l)
J=[(a,ty,H,'') for a,ty in (('00c9d710','int'),('00c9dd10','short'),('00c9dd10','u16'),('00c9e108','u16'),('00c9e108','short'),('00c9ecd8','u32'),('00c9e8e0','long long'),('00c9e500','U8'))]
for r in ThreadPool(4).map(g,J): print(r)
J=[]
RU=['v = v * base + d;','v = d + v * base;','v = base * v + d;']
CP=['d >= base','base <= d','!(d < base)','!(base > d)']
for vt,wt,dt,ru,cp,pp in itertools.product(('long long','U8'),('long long','U8'),('long long','U8'),RU,CP,('const char* p = b + i; ','','const char* p = b; ')):
    x=H.replace('if (d >= base) break;','if (%s) break;'%cp).replace('v = v * base + d;',ru).replace('U8 v = 0; const char* p = b + i; ',dt+' v = 0; '+pp).replace('long long v = 0; char neg','%s v = 0; char neg'%vt).replace('long long w;',wt+' w;').replace('long long& out',wt+'& out')
    for a,ty in (('00c9e8e0','long long'),('00c9e500','U8')): J.append((a,ty,x,(vt,wt,dt,ru,cp,pp)))
R=sorted(ThreadPool(4).map(g,J))
for a in ('00c9e8e0','00c9e500'):
    print(*[r for r in R if r[1]==a][:4],sep='\n')
