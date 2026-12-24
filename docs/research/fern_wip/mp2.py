from mn1 import SC
from mab import *; F.clear()
from mam import main
import itertools as it
def H(l,vol=0,g=0):
 # l: lock style
 t=TRAP
 a=['if (!b) { %s } else CALL;'%t,'if (b) CALL; else { %s }'%t,'if (!b) { %s return; } CALL;'%t][l]
 X=SC+'extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);\n'
 X+='struct Mx { u64 x[3]; bool b; void lock() { %s } void unlock() { %s } };\n'%(a.replace('CALL','fn_0105af08(this, 0)'),a.replace('CALL','fn_0105af28(this)'))
 X+='struct Sem { u32 h; bool b; void wait() { %s } void post() { %s } };\n'%(a.replace('CALL','sc4(h, 0, 92)'),a.replace('CALL','sc4(h, 1, 94)'))
 X+='struct Cv { bool b; int c[2]; void sig() { if (!b) { %s } fn_0105b228(c); } void wt() { if (!b) { %s } fn_0105afa8(c, 0); } };\n'%(t,t)
 X+='struct N { N* nx; }; struct M { u8 a, b; };\n'
 G=['wait: s.wait(); m.lock(); if (n <= i) { TT } u32 r = p[i++]; m.unlock(); return r;','s.wait(); m.lock(); if (n <= i) { TT } u32 k = i++; u32 r = p[k]; m.unlock(); return r;','s.wait(); m.lock(); if (n <= i) { TT } u32 k = i; i = k + 1; u32 r = p[k]; m.unlock(); return r;'][g].replace('wait: ','').replace('TT',t)
 X+='struct Sp { u32* p; u32 i, n; Sem s; Mx m; u32 get() { %s } void put(u32 v) { m.lock(); p[--i] = v; m.unlock(); s.post(); } };\n'%G
 G=['s.wait(); if (!hd) { TT } m.lock(); N* r = hd; hd = r->nx; m.unlock(); return r;','s.wait(); if (hd == 0) { TT } m.lock(); N* r = hd; hd = hd->nx; m.unlock(); return r;']['01'.find(str(g)) if g<2 else 0].replace('TT',t)
 X+='struct Lp { u32 v, c; N* hd; Sem s; Mx m; N* get() { %s } void put(N* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };\n'%G
 return X
HS=[H(l,0,g) for l in (0,1) for g in (0,1,2)]
C('00b38cf4','P2Sp',*[h+'u32 f(Sp* p) { return p->get(); }' for h in HS])
C('00b38bc0','P2Spj',*[h+'void f(Sp* p, u32 v) { p->put(v); }' for h in HS[::3]])
C('00b38f14','P2Lp',*[h+'N* f(Lp* p) { return p->get(); }' for h in HS])
C('00b38e08','P2LpP1N',*[h+'void f(Lp* p, N* n) { p->put(n); }' for h in HS[::3]])
T='extern "C" int fn_00b3970c(void*, void*, int); extern "C" int fn_00b3254c(void*, void*, u32, int);\nstruct T { int x[10]; Sp sp;  };\n'
C('00b3b0cc','P1T',*[h+T+'void f(T* t) { M* m = (M*)t->sp.get(); %s fn_00b3970c((char*)t + 96, m, 112); }'%b for h in HS for b in ('m->a = 0; m->b = 1;','m->b = 1; m->a = 0;')])
C('00b3b1ec','P1T',*[h+T+'void f(T* t) { M* m = (M*)t->sp.get(); %s fn_00b3970c((char*)t + 96, m, 112); }'%b for h in HS for b in ('m->a = 1; m->b = 0;','m->b = 0; m->a = 1;')])
C('00b3b728','P1T',*[h+T+'M* f(T* t) { M* m = (M*)t->sp.get(); %s fn_00b3970c((char*)t + 96, m, 112); return m; }'%b for h in HS for b in ('m->a = 0; m->b = 0;','m->b = 0; m->a = 0;')])
T2=T+'struct U { int x[48]; Lp a; Lp b; };\n'
C('00b3b488','P1UPj',*[h+T2+'N* f(U* t, u32* o) { N* n = t->b.get(); *o = t->b.v; fn_00b3254c(n, 0, 0, 0); return n; }' for h in HS])
C('00b3b5b8','P1UPjb',*[h+T2+'N* f(U* t, u32* o, bool k) { N* n = t->a.get(); *o = t->a.v; %s fn_00b3254c(n, (char*)n + 128, s, 0); return n; }'%b for h in HS for b in ('u32 s = t->a.v - 128; if (k && s > 24576) s = 24576;','u32 s = t->a.v; s -= 128; if (k) { if (s > 24576) s = 24576; }')])
T3='struct W { char x[348]; int n; char y[4216]; Mx m; Cv c; int k; u32 mask; int w[11]; int e; };\n'
C('00b39158','P1W',*[h+T3.replace('Cv c; int k;',cv)+'void f(W* t) { %s }'%b for h in HS[::3] for cv in ('Cv c;',) for b in ('int n = t->n; t->m.lock(); if ((1 << n) - 1 == t->mask) { t->e = 0; t->mask = 0; } t->c.sig(); t->m.unlock();',)])
C('00b3903c','P1W',*[h+T3.replace('Cv c; int k;','Cv c;')+'void f(W* t) { %s }'%b for h in HS[::3] for b in ('u32 v = (1 << t->n) - 1; t->m.lock(); while ((t->mask & v) != v) t->c.wt(); t->m.unlock();','u32 v = (1 << t->n) - 1; t->m.lock(); while ((v & t->mask) != v) t->c.wt(); t->m.unlock();')])
F['00b3b0cc']+=[(k+'v',s.replace('extern "C" int fn_00b3970c','extern "C" void fn_00b3970c')) for k,s in F['00b3b0cc']]+[(k+'r',s.replace('void f(','int f(').replace('fn_00b3970c((char','return fn_00b3970c((char')) for k,s in F['00b3b0cc']]
F['00b3b1ec']+=[(k+'v',s.replace('extern "C" int fn_00b3970c','extern "C" void fn_00b3970c')) for k,s in F['00b3b1ec']]+[(k+'r',s.replace('void f(','int f(').replace('fn_00b3970c((char','return fn_00b3970c((char')) for k,s in F['00b3b1ec']]
if __name__=='__main__': main()
