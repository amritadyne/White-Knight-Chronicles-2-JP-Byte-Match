from mab import *
from mp2 import H,TRAP
F.clear()
from mam import main
import itertools as it
h=H(0,0,1).replace('struct M { u8 a, b; };','struct M { u8 a, b; char x[102]; u32 c; int y; };').replace('void wt() {','void bc() { if (!b) { %s } fn_0105b268(c); } void wt() {'%TRAP)
h='extern "C" int fn_0105b268(void*);\n'+h
ST='extern "C" { static __attribute__((noinline)) void fn_00b3970c(void* a, void* b, int c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }\n'
C('00b39b00','P1T',h+'struct T { int x[4]; Sp sp; };\nu32 f(T* t) { return t->sp.get(); }')
C('00b39c10','P1T',*[h+'struct T { int x[10]; Sp sp; };\nM* f(T* t) { M* m = (M*)t->sp.get(); %s return m; }'%b for b in ('m->b = 0; m->a = 0;','m->a = 0; m->b = 0;')])
C('00b399b0','P1TP1M',*[h+'struct T { M* a; int y; u32 n; int z; Sp sp; };\nvoid f(T* t, M* m) { %s t->sp.put((u32)m); }'%b for b in ('if ((u32)(m - t->a) >= t->n) { %s }'%TRAP,'u32 i = m - t->a; if (!(i < t->n)) { %s }'%TRAP)])
QN='struct N2 { int v; N2* nx; void* p; }; struct Q { N2* hd; N2* tl; N2* fr; int z; Mx m; Mx m2; Cv c; int cnt; %s };\n'
P=[]
for al in ('N2* al() { N2* n = fr; if (!n) { TT } fr = n->nx; return n; }','N2* al() { if (!fr) { TT } N2* n = fr; fr = n->nx; return n; }'):
 for ini in it.permutations(('n->v = v;','n->nx = 0;','n->p = p;')):
  for ap in ('if (tl) tl->nx = n; else hd = n; tl = n;','if (!tl) hd = n; else tl->nx = n; tl = n;'):
   P.append(h+QN%al.replace('TT',TRAP)+'struct Q2 : Q { void ap(N2* n) { %s } void put(void* p, int v) { m.lock(); N2* n = al(); %s ap(n); m.unlock(); m2.lock(); cnt++; c.bc(); m2.unlock(); } };\nvoid f(Q2* q, void* p, int v) { q->put(p, v); }'%(ap,' '.join(ini)))
C('00b3970c','P2Q2Pvi',*P)
W='struct W { bool b0, b1; M* cur; int x8; int x12; char x[332]; int n; char y[4216]; Mx m; Cv c; u32 mask; int w[11]; int e; void add() { %s } };\n'
P=[]
for ad in ('int k = n; m.lock(); if ((1 << k) - 1 == mask) { e = 0; mask = 0; } c.sig(); m.unlock();',):
 for o in it.permutations(('t->cur = 0;','t->x8 = 0;','t->x12 = 0;')):
  for p in ('if (t->b0) { %s } t->b0 = true; '%TRAP,'if (t->b0) { %s } '%TRAP):
   P.append(h+W%ad+'void f(W* t) { %s %s %s t->add(); }'%(p,' '.join(o),'' if 'true' in p else 't->b0 = true;'))
C('00b39404','P1W',*P)
P=[]
for a in ('if (t->b1 || t->cur) { %s }'%TRAP,'if (!(!t->b1 && t->cur == 0)) { %s }'%TRAP):
 for z in ('m->b = 0; m->a = 0;','m->a = 0; m->b = 0;'):
  for e in it.permutations(('t->b1 = true;','m->c = t->x8++;','t->cur = m;','t->x12 = 0;')):
   P.append(h+ST+'struct Q { int x; }; struct T { bool b0, b1; M* cur; int x8, x12; int x[6]; Sp sp; Q q; };\nvoid f(T* t) { %s M* m = (M*)t->sp.get(); %s fn_00b3970c(&t->q, m, 112); %s }'%(a,z,' '.join(e)))
C('00b3d670','P1T',*P)
G='extern "C" int fn_00bcdc80(const char*, ...); extern "C" int fn_00bcc1d0(const char*, ...); extern "C" void fn_0105b1a8(u64); struct Q { int x; };\nstruct GG { int x[6]; Lp p; Q q; }; extern GG g __asm__("lbl_01550c80"); struct NV { int v; };\n'
C('00b3b30c','v',*[h+ST+G+'void f() { fn_00bcdc80("queue push thread"); sc3(1000, 141); for (%s i = 0; i %s; i++) { NV* n = (NV*)g.p.get(); n->v = i; fn_00b3970c(&g.q, n, 65536); fn_00bcc1d0("push %%x %%d\\n", n, n->v); sc3(100, 141); } fn_0105b1a8(0); }'%x for x in (('int','< 100'),('u32','!= 100'))])
ST2='extern "C" void* fn_00b39548(void*, int*);\n'
C('00b3bea0','v',*[h+ST2+G+'void f() { fn_00bcdc80("queue pop thread"); int v; for (%s i = 0; i %s; i++) { NV* n = (NV*)fn_00b39548(&g.q, &v); fn_00bcc1d0("pop %%x %%d\\n", n, n->v); g.p.put((N*)n); sc3(190, 141); } fn_0105b1a8(0); }'%x for x in (('int','< 100'),('u32','!= 100'))])
AT='extern "C" int fn_0105b1e8(void*, void*, void*);\n#define SCA sc90\nstruct SA { u32 a, b; u64 k; int f, g; char n[8]; }; struct MA { u32 a, b; char n[8]; };\nstatic inline int sc90(u64 a, u64 b, u64 c, u64 d) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 p3 __asm__("5") = c; register u64 p4 __asm__("6") = d; register u64 n __asm__("11") = 90; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(p3), "+r"(p4), "+r"(n) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\n'
SI='static inline void si(Sem* s, int n) { SA a; a.a = 2; a.b = 512; a.k; a.f = 0; a.n[0] = 0; sc90((u64)(u32)&s->h, (u64)(u32)&a, n, n); s->b = true; }\nstatic inline void mi(Mx* m) { MA a; a.a = 2; a.b = 32; a.n[0] = 0; fn_0105afe8(m, &a); m->b = true; }\n'.replace('a.k;','')
C('00b38944','P2LpPcjj',*[h+AT+SI+'void f(Lp* p, char* b, u32 sz, u32 n) { p->v = n; p->hd = 0; p->c = sz / n; %s si(&p->s, p->c); mi(&p->m); }'%l for l in ('for (u32 i = 0; i < p->c; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += n; }','u32 k = p->c; for (u32 i = 0; i < k; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += n; }')])
C('00b38800','P2SpPjjjj',*[h+AT+SI+'void f(Sp* p, u32* b, u32 v, u32 st, u32 n) { %s }'%l for l in ('mi(&p->m); si(&p->s, n); p->n = n; p->i = 0; p->p = b; for (u32 i = 0; i < n; i++) { b[i] = v; v += st; }','mi(&p->m); si(&p->s, n); p->p = b; p->i = 0; p->n = n; for (u32 i = 0; i < n; i++) { *b++ = v; v += st; }')])
if __name__=='__main__': main()
