import tryd,os; S=os.environ['S']
def go(a,V,fl=['-O3'],pre='o3'):
    r=tryd.score(a,V,fl); print(a,[x[0] for x in r][:40]); m=min(range(len(V)),key=lambda i:r[i][0]); print('; '.join(r[m][1])[:700])
    open(S+'/u2/last_%s.cpp'%a,'w').write(V[m]); print(V[m][-300:])
    if r[m][0]==0: open(S+'/gm/%s_%s.cpp'%(pre,a),'w').write(V[m])
if __name__=='__main__':
    s=open('/home/user/land/src/game/o3_00b04be8.cpp').read().replace('_00b04be8','').replace('extern "C" void stub_any();\n','')
    i=s.index('void* f('); H=s[:i].replace('Nd* n; inline','Nd* n; u32 lim; inline'); V=[]
    for c in ('m + *(u32*)((char*)c->b + 60) > c->lim',):
     for t in ('if (C) { c->grow(); return fn_00b3258c(c->b, n); } if (!c->b->fit(n)) c->grow(); return c->b->get(n);','if (C) { c->grow(); return (void*)(u32)fn_00b3258c(c->b, n); } if (!c->b->fit(n)) { c->grow(); } return c->b->get(n);'):
      V.append(H+'void* f(C* c, u32 n, u32 m) { %s }\n// as ._Z1fP1Cjj 00b04db4\n'%t.replace('C)',c+')',1))
    go('00b04db4',V)
    s=open('/home/user/land/src/game/o3_00b590c4.cpp').read().replace('_00b590c4','').replace('extern "C" void stub_any();\n','')
    i=s.index('static inline void sw('); H=s[:i]; V=[]
    for th in ('','throw()'):
     for ty in ('u8','int','u32'):
      for b in ('Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op(0);','sw(t->q, i, p); fn_00b8313c(t->q->p + 104); t->h[i] = Op(0);'):
       V.append(H+'extern "C" void fn_00b7b0e8(Q*, u8, const Sm*);\nstatic inline void sw(Q* q, %s i, void* p) { if (p) { D* d = fn_00b63400(p); Sm s(fn_00b7798c(d->a & 159), (d->a & 32) ? 1 : 2, d); fn_00b7b0e8(q, i, &s); } else fn_00b7b0e8(q, i, 0); }\nvoid f(T* t, int i, void* p) { %s }\n// as ._Z1fP1TiPv 00b585a0\n'%(ty,b))
    go('00b585a0',V)
