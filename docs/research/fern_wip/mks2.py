from ol import *
import re
s=open(S+'/si4.cpp').read(); C='// Puts an item in its place in a sorted, counted list.\n'
open(S+'/q3/sg_00bd2178.cpp','w').write(C+s)
for a,dec,call in (('00bd3450','extern "C" u32 fn_00bce97c(void* p, int n);','fn_00bce97c(&%s->d, 16)'),('00bd3a04','extern "C" u32 fn_00081d9c(void* p);','fn_00081d9c(&%s->d)')):
    T=bat.target(a); V=[]
    for m in range(4):
        z=s.replace('fn_00bd2178','fn_'+a).replace('struct kitem : OLink<kitem> { char pad[36]; u32 k; };','struct kitem : OLink<kitem> { u32 n; char d[16]; };').replace('typedef OList<kitem> L;','typedef OList<kitem> L;\n'+dec)
        z=re.sub(r'static inline int cmpi\(.*\n','static inline key getk(kitem* x) { return key(%s); }\n'%(call%'x'),z)
        w=lambda v:(call%v if m&1 else 'getk(%s)'%v)
        z=re.sub(r'key\((\w+)->k\)',lambda q:'key(%s)'%w(q[1]) if m<2 or m&1 else w(q[1]),z).replace('key k = x->k;','key k = %s;'%w('x'))
        V.append(z)
    def f(t):
        r=compf('fn_'+a,t[0],t[1],['-O2']); return (bat.sc(T,r[1]),t[0],t[1]) if r!='x' else (9999,t[0],t[1])
    R=sorted(ThreadPool(4).map(f,list(enumerate(V)))); print(a,[x[:2] for x in R[:5]],len(T),[e[-300:] for e in ERR[:1]]); open(S+'/mks_%s.cpp'%a,'w').write(R[0][2])
    if R[0][0]==0: open(S+'/q3/sg_%s.cpp'%a,'w').write(C+R[0][2])
