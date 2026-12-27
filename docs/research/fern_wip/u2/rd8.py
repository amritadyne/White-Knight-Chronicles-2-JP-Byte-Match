import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
def g3(addr,V,w=700,fl=['-O3'],pre='o3'):
    r,D=bat.score(addr,V,fl=fl); m=min(r); i=r.index(m); print(addr,sorted(r)[:8],i); 
    if m==999: open("build/try/qx_e.cpp","w").write(V[i]); print(os.popen("python3 tools/try.py build/try/qx_e.cpp 2>&1 | grep error | head -3").read()); return
    if m: bat.show(addr,D[i],w); open(S+'/keep/qz_%s.cpp'%addr,'w').write(V[i])
    else: open(S+'/gm/%s_%s.cpp'%(pre,addr),'w').write(V[i])
t=open('/home/user/land/src/game/'+[f for f in os.listdir('/home/user/land/src/game') if f.endswith('00b3970c.cpp')][0]).read()
H=t[t.rindex('#include "wkc2.h"'):t.index('void f_00b3970c(')]
def tp(a): return H.replace('00b3970c',a)
if __name__=='__main__':
    A='00b39270'; V=[]
    for q in ('Q_ q0; '[:0],):
      for ge in ('bool e = true; m2.lock(); if (cnt) { cnt--; e = false; } m2.unlock(); if (e) return 0; void* p = 0; m.lock(); ',
                 'm2.lock(); bool e = true; if (cnt != 0) { cnt--; e = false; } m2.unlock(); if (e) return 0; m.lock(); void* p = 0; '):
       for bd in ('N2_* n = hd; if (n) { hd = n->nx; *v = n->v; p = n->p; n->nx = fr; fr = n; if (!hd) { hd = tl = 0; } } ','N2_* n = hd; if (n) { *v = n->v; p = n->p; hd = n->nx; n->nx = fr; fr = n; if (!hd) { tl = 0; hd = 0; } } ','N2_* n = hd; if (n) { hd = n->nx; int k = n->v; p = n->p; n->nx = fr; fr = n; *v = k; if (hd == 0) { tl = 0; hd = 0; } } ','N2_* n = hd; if (n) { hd = n->nx; *v = n->v; p = n->p; fre(n); if (!hd) { tl = 0; hd = 0; } } ','N2_* n = hd; if (n) { hd = n->nx; *v = n->v; p = n->p; fre(n); if (!hd) ini(); } '):
        x=tp(A).replace('void put(void* p, int v) {','void fre(N2_* n) { n->nx = fr; fr = n; } void ini() { hd = 0; tl = 0; } void* tg(int* v) { '.replace('N2_*','N2_%s*'%A)+ge+bd.replace('N2_*','N2_%s*'%A)+'m.unlock(); return p; } void put(void* p, int v) {')
        x=x.replace('int cnt;','volatile int cnt;')
        V.append(x+'void* f(Q_%s* q, int* v) { return q->tg(v); }\n// as ._Z1fP10Q_%sPi %s\n'%((A,)*3)); V.append(V[-1].replace('volatile int cnt;','int cnt;'))
    g3(A,V)
    A='00b3bd0c'; V=[]
    EX='extern "C" void fn_00b3254c(void*, int, int, int); extern "C" void fn_00b3970c(void*, void*, int);\nstruct Jt { u8 a; bool b, c; u8 d; char* m_4; u32 m_8, m_12; char z[232]; Lp_%s m_248; };\n'%A
    for ck in ('if (!j->b || !j->m_4) TR if (j->c || j->m_12) TR ','if (!j->b || j->m_4 == 0) TR if (j->c) TR else if (j->m_12) TR '):
     for bd in ('N_%s* n = j->m_248.get(); fn_00b3254c(n, 0, 0, 0); PUT j->b = 0; j->m_4 = 0;','N_%s* n = j->m_248.get(); u32 v = j->m_248.v; fn_00b3254c(n, 0, 0, 0); PUT j->b = 0; j->m_4 = 0;','u32 v; N_%s* n = j->m_248.ge(v); fn_00b3254c(n, 0, 0, 0); PUT j->b = 0; j->m_4 = 0;'):
      for pt in ('((char*)n)[80] = 1; fn_00b3970c(j->m_4 + 8, n, vv);','char* q = j->m_4 + 8; ((char*)n)[80] = 1; fn_00b3970c(q, n, vv);'):
       b=(ck+bd%A).replace('PUT',pt).replace('TR','__asm__ volatile ("tw 31,1,1");').replace('vv','v' if 'u32 v' in bd else 'j->m_248.v')
       V.append(tp(A).replace('N_%s* get()'%A,'N_%s* ge(u32& w) { N_%s* r = get(); w = v; return r; } N_%s* get()'%(A,A,A))+EX+'void f(Jt* j) { %s }\n// as ._Z1fP2Jt %s\n'%(b,A))
    g3(A,V)
