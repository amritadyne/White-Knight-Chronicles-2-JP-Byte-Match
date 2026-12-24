import mq1; from mq1 import h,ST,ST2,G,AT,SI,QN,TRAP
from mab import *
F.clear()
from mam import main
import itertools as it
P=[]
MM='struct M { u8 a, b; char x[102]; u32 c; int y; };'
for m,b in ((MM,'M* m = t->g(); return m;'),(MM,'return t->g();'),(MM.replace('u8 a, b;','bool a, b;'),'return t->g();'),(MM.replace('u8 a, b;','volatile u8 a, b;'),'return t->g();')):
 for g in ('M* m = (M*)sp.get(); m->b = 0; m->a = 0; return m;','M* m = (M*)sp.get(); m->a = 0; m->b = 0; return m;','M& m = *(M*)sp.get(); m.b = 0; m.a = 0; return &m;','M* m = (M*)sp.get(); m->ini(); return m;','u32 u = sp.get(); M* m = (M*)u; m->b = 0; m->a = 0; return m;','u32 u = sp.get(); M* m = (M*)u; m->a = 0; m->b = 0; return (M*)u;'):
  P.append(h.replace(MM,m.replace('int y; }','int y; void ini() { a = 0; b = 0; } }'))+'struct T { int x[10]; Sp sp; M* g() { %s } };\nM* f(T* t) { %s }'%(g,b))
P.append(h+'struct T { int x[10]; Sp sp; };\nstatic inline M* go(T* t, u8 p, u8 q) { M* m = (M*)t->sp.get(); m->a = p; m->b = q; return m; }\nM* f(T* t) { return go(t, 0, 0); }')
P.append(P[-1].replace('m->a = p; m->b = q;','m->b = q; m->a = p;'))
C('00b39c10','P1T',*P)
P=[]
NN='struct N2 { int v; N2* nx; void* p; };\n'
for al in ('N2* al() { N2* n = fr; if (!n) { TT } fr = n->nx; return n; }',):
 for ap in ('if (!tl) { tl = n; hd = n; } else { tl->nx = n; tl = n; }','if (tl) { tl->nx = n; tl = n; } else { tl = n; hd = n; }','if (tl) { tl->nx = n; tl = n; } else { hd = n; tl = n; }','if (tl) { tl->nx = n; tl = n; } else hd = tl = n;'):
  for lst in (0,1,2,3):
   al2=al.replace('TT',TRAP)
   if lst==0: X='struct Q { N2* hd; N2* tl; N2* fr; int z; Mx m; Mx m2; Cv c; int cnt; %s void ap(N2* n) { %s } void put(void* p, int v) { m.lock(); N2* n = al(); n->v = v; n->nx = 0; n->p = p; ap(n); m.unlock(); m2.lock(); cnt++; c.bc(); m2.unlock(); } };\n'%(al2,ap)
   if lst==1: X='struct Li { N2* hd; N2* tl; N2* fr; int z; Mx m; %s void ap(N2* n) { %s } void add(void* p, int v) { m.lock(); N2* n = al(); n->v = v; n->nx = 0; n->p = p; ap(n); m.unlock(); } };\nstruct Ev { Mx m2; Cv c; int cnt; void inc() { m2.lock(); cnt++; c.bc(); m2.unlock(); } };\nstruct Q { Li l; Ev e; void put(void* p, int v) { l.add(p, v); e.inc(); } };\n'%(al2,ap)
   if lst==2: X='struct Q { N2* hd; N2* tl; N2* fr; int z; Mx m; Mx m2; Cv c; int cnt; %s void ap(N2* n) { %s } void add(void* p, int v) { m.lock(); N2* n = al(); n->v = v; n->nx = 0; n->p = p; ap(n); m.unlock(); } void put(void* p, int v) { add(p, v); m2.lock(); cnt++; c.bc(); m2.unlock(); } };\n'%(al2,ap)
   if lst==3: X='struct Q { N2* hd; N2* tl; N2* fr; int z; Mx m; Mx m2; Cv c; int cnt; %s void ap(N2* n) { %s } void add(void* p, int v) { Mx& k = m; k.lock(); N2* n = al(); n->v = v; n->nx = 0; n->p = p; ap(n); k.unlock(); } void inc() { Mx& k = m2; k.lock(); cnt++; c.bc(); k.unlock(); } void put(void* p, int v) { add(p, v); inc(); } };\n'%(al2,ap)
   P.append(h+NN+X+'void f(Q* q, void* p, int v) { q->put(p, v); }')
C('00b3970c','P1QPvi',*P)
P=[]
for z in ('m->b = 0; m->a = 0;','m->a = 0; m->b = 0;'):
 for e in ('t->b1 = true; t->x12 = 0; m->c = t->x8; t->cur = m; t->x8++;','t->b1 = true; t->x12 = 0; int k = t->x8; m->c = k; t->cur = m; t->x8 = k + 1;','t->b1 = true; t->x12 = 0; m->c = t->x8; t->cur = m; t->x8 = t->x8 + 1;','t->x12 = 0; t->b1 = true; m->c = t->x8; t->x8++; t->cur = m;'):
  P.append(h+ST+'struct Q { int x; }; struct T { bool b0, b1; M* cur; int x8, x12; int x[6]; Sp sp; Q q; };\nvoid f(T* t) { %s M* m = (M*)t->sp.get(); %s fn_00b3970c(&t->q, m, 112); %s }'%('if (t->b1 || t->cur) { %s }'%TRAP,z,e))
C('00b3d670','P1T',*P)
C('00b3b30c','v',*[h+ST+G+'void f() { fn_00bcdc80("queue push thread"); sc3(1000, 141); %sfor (%s i = 0; %s; i++) { NV* n = (NV*)%sp.get(); n->v = i; fn_00b3970c(&%sq, n, 65536); fn_00bcc1d0("push %%x %%d\\n", n, n->v); sc3(100, 141); } fn_0105b1a8(0); }'%(r,t,c,g,g) for r,g in (('GG* k = &g; ','k->'),('','g.')) for t,c in (('u64','i < 100'),('long long','i < 100'),('u64','i != 100'),('unsigned long','i < 100'))])
C('00b3bea0','v',*[h+ST2+G+'void f() { fn_00bcdc80("queue pop thread"); %sint v; for (%s i = 0; %s; i++) { NV* n = (NV*)fn_00b39548(&%sq, &v); fn_00bcc1d0("pop %%x %%d\\n", n, n->v); %sp.put((N*)n); sc3(190, 141); } fn_0105b1a8(0); }'%(r,t,c,g,g) for r,g in (('GG* k = &g; ','k->'),('','g.')) for t,c in (('int','i < 100'),('u32','i < 100'),('int','i != 100')) ])
SI2=SI.replace('a.f = 0;','a.k = 0; a.f = 0;')
SM='struct Ini { static inline void s(Sem* s, int n) { si(s, n); } };\n'
P=[]
for s_ in (SI2,SI2.replace('int n)','u32 n)'),SI2.replace('a.k = 0; a.f = 0; a.n[0] = 0;','a.n[0] = 0; a.k = 0; a.f = 0;')):
 for c in ('p->c','k'):
  for l in ('for (u32 i = 0; i < p->c; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += n; }','for (u32 i = 0; i < k; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += n; }','for (u32 i = 0; i < k; i++, b += n) { ((N*)b)->nx = p->hd; p->hd = (N*)b; }'):
   P.append(h+AT+s_+'static inline void ini(Lp* p, char* b, u32 sz, u32 n) { p->v = n; p->hd = 0; u32 k = sz / n; p->c = k; %s si(&p->s, %s); mi(&p->m); }\nvoid f(Lp* p, char* b, u32 sz, u32 n) { ini(p, b, sz, n); }'%(l,c))
C('00b38944','P2LpPcjj',*P)
P=[]
for l in ('for (u32 i = 0; i < n; i++) { b[i] = v; v += st; }','for (u32 i = 0; i < n; i++) { *b++ = v; v += st; }','for (u32 i = 0; i < n; i++, v += st) p->p[i] = v;'):
 for s in ('p->p = b; p->i = 0; p->n = n;','p->n = n; p->i = 0; p->p = b;'):
  for o in ('mi(&p->m); si(&p->s, n); %s %s','%s %s'):
   P.append(h+AT+SI2+'struct Sp2 { u32* p; u32 i, n; Sem s; Mx m; void ini(u32* b, u32 v, u32 st, u32 n) { Sp2* p = this; %s } };\nvoid f(Sp2* p, u32* b, u32 v, u32 st, u32 n) { p->ini(b, v, st, n); }'%(('mi(&p->m); si(&p->s, n); %s %s'%(s,l)) if o[0]=='m' else 'mi(&p->m); si(&p->s, n); p->p = b; p->i = 0; p->n = n; '+l))
C('00b38800','P3Sp2Pjjjj',*P)
if __name__=='__main__': main()
