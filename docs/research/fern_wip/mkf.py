from ol import *
import re
from multiprocessing.pool import ThreadPool
s=open(S+'/lf5.cpp').read()
for a,ins,dec,call in (('00bd3824','00bd3450','extern "C" u32 fn_00bce97c(void* p, int n);','fn_00bce97c(&%s->d, 16)'),('00bd3dcc','00bd3a04','extern "C" u32 fn_00081d9c(void* p);','fn_00081d9c(&%s->d)')):
    T=bat.target(a); V=[]
    for u,ov in itertools.product(('u32','key','const key&'),(0,1,2)):
        z=s.replace('fn_00bd2524','fn_'+a).replace('00bd2178',ins).replace('struct kitem : OLink<kitem> { char pad[36]; u32 k; };','struct kitem : OLink<kitem> { u32 n; char d[16]; };').replace('typedef OList<kitem> L;','typedef OList<kitem> L;\n'+dec)
        z=z.replace('static inline int cmpk(const','static inline key getk(kitem* x) { return key(%s); }\nstatic inline u32 getu(kitem* x) { return %s; }\nstatic inline int cmpk(const'%(call%'x',call%'x'),1)
        z=re.sub(r'static inline int cmpk3.*\n|static inline kitem\* find[vri]\(.*\n','',z)
        P=[call%'p','getk(p)','getu(p)'];X=[call%'x','getk(x)','getu(x)']
        for i in range(3):
          for w in ('&(const key&)key(%s)','&(const key&)%s'):
            if i==0 and '(const key&)%s'in w: continue
            y=z.replace('&(const key&)key(p->k)',w%P[i]).replace('key k = x->k;','key k = %s;'%X[ov]); V.append(y)
            y=z.replace('int c = fn_0007d664(&k, &(const key&)key(p->k));','key t = %s; int c = fn_0007d664(&k, &t);'%P[i]).replace('key k = x->k;','key k = %s;'%X[ov]); V.append(y)
    V=list(dict.fromkeys(V))
    def f(t):
        r=compf('fn_'+a,t[0],t[1],['-O2']); return (bat.sc(T,r[1]),t[0],t[1]) if r!='x' else (9999,t[0],t[1])
    R=sorted(ThreadPool(4).map(f,list(enumerate(V)))); print(a,[x[:2] for x in R[:5]],len(T),[e[-300:] for e in ERR[:1]]); open(S+'/mkf_%s.cpp'%a,'w').write(R[0][2])
    if R[0][0]==0: open(S+'/q2/sg_%s.cpp'%a,'w').write('// Adds an item to the sorted, counted list unless its key is already there.\n'+R[0][2])
