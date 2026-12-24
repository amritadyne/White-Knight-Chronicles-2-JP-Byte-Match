import sys,os
import nb6; from nb6 import *
def body(s): return s.split('\n// as')[0].split('nop\\n");\n')[-1].replace('#include "wkc2.h"\n','')
O7=[body(s).replace(TB,TB2) for _,s in F['00b7eec4'] if '@' not in _]
F.clear()
from mam import main
C('00b7eec4','Pv',*(O7+[s.replace('struct Rg { int i; En e[64];','struct Rg { int i; En e[64];').replace('t - t0','t - t0') for s in O7[:0]]))
LX='extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }\nextern char co[] __asm__("lbl_01552ac0");\n'
MX='struct Mx { u32 x[6]; inline int lk() { int r = fn_0105af08(this, 0); if (r != 0) fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "[mx] (error) sys_lwmutex_lock() failed in mutex_lock(), ret val = "), r)); return r; } inline void ul() { if (fn_0105af28(this) != 0) fn_00c6b7a8(fn_00c61740(co, "[mx] (error) sys_lwmutex_unlock() failed in mutex_unlock()")); } };\n'
P=[]
GS='struct Gs { u32 z[4]; u64 n16; u64 m24; char z1[%d]; Mx m; char z2[5]; bool b2269; char z3[14]; u32 n2284; }; Gs g __asm__("lbl_01551208");\nextern "C" u32* fn_0105ad88(u32);\n'%(2240-32)
for a in ('if (!g.b2269) return; ',):
 for b in ('g.n16++; g.m.lk(); g.n2284++; if (g.n2284 >= g.m24) *fn_0105ad88(73) = 0; g.m.ul();','g.n16++; g.m.lk(); if (++g.n2284 >= g.m24) *fn_0105ad88(73) = 0; g.m.ul();'):
  P.append(SA+LX+MX+GS+'void f() { %s%s }'%(a,b)); P.append(SA+LX+MX+GS.replace('Gs { u32','Gs { inline void go(); u32')+'inline void Gs::go() { %s%s }\nvoid f() { g.go(); }'%(a.replace('g.',''),b.replace('g.','')))
C('00b7f018','v',*P)
P=[]
GQ='struct Ct { u32 a, b; }; struct Gq { char z[664]; Ct* c; char z2[2224-668]; u32 g1, g2; }; Gq g __asm__("lbl_01551208");\nextern "C" { u32* fn_0105ad88(u32); Ct* fn_01058d68(); int fn_0105aba8(u32, u32*); int fn_00bcc1d0(const char*, ...); int fn_00bcdc80(const char*); static __attribute__((noinline)) void fn_00b795c8() { stub_any(); } }\nstruct T { u32 z[12]; u32 w; bool b; };\n'
import mr9
SC='static inline void slp(u32 us) { register u64 n __asm__("11") = 141; register u64 a __asm__("3") = us; __asm__ volatile("sc" : "+r"(a), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "cr0", "cr1", "cr5", "cr6", "cr7", "ctr", "xer", "memory"); }\n'
B1='g.c = fn_01058d68(); slp(50); i++; if (i >= 20000) { fn_0105aba8(g.c->b, &g.g1); fn_0105aba8(g.c->a, &g.g2); if (i == 20000) { fn_00bcc1d0("get=%u(%u) ", g.g1, g.c->b); fn_00bcc1d0("put=%u(%u)\\n", g.g2, g.c->a); fn_00bcdc80("call cellGcmDumpGraphicsError"); fn_00b795c8(); } }'
for w in ('u32 i = 0; while (t->w > *fn_0105ad88(72)) { %s }','for (u32 i = 0; t->w > *fn_0105ad88(72); ) { %s }'):
 for z in ('if (!t->b) return; %s t->b = false;','if (t->b) { %s t->b = false; }'):
  P.append(SA+GQ+SC+'void f(T* t) { %s }'%(z%(w%B1)))
C('00b7a5e4','P1T',*P)
P=[]
for op in ('static inline','inline'):
 for r in ('if (--*o->p24 == 0) { fn_0105acc8((u8)o->h); fn_00b88480(o->h); fn_00bc8190(o->p24); }','if (--*o->p24 == 0) { u32 h = o->h; fn_0105acc8(h); fn_00b88480(h); fn_00bc8190(o->p24); }'):
  for r2 in ('if (--*o->p28 == 0) fn_00bc8190(o->p28);','int* q = o->p28; if (--*q == 0) fn_00bc8190(q);'):
   for d in ('if (o->p8) o->p8->v1();','delete o->p8;'):
    P.append(SA+'extern "C" { void fn_0105acc8(u8); void fn_00b88480(u32); void fn_00bc8190(void*); static __attribute__((noinline)) void fn_00b7b438(void* t) { __asm__("" : : "r"(t)); stub_any(); } }\nstruct Vv { virtual ~Vv(); virtual void w(); };\nstruct Ob : Vv { u32 a4; Vv* p8; u32 h; u32 a16; bool b20, b21; int* p24; int* p28; };\nvoid f(void* t, Ob* o) { fn_00b7b438(t); %s if (o->b20) { %s } if (o->b21) { %s } delete o; }'%(d.replace('v1()','~Vv()') if 0 else 'delete o->p8;',r,r2))
C('00b7b63c','PvP2Ob',*dict.fromkeys(P))
P=[]
for tab in ('"\\t"',):
  P.append(SA+LX+'struct Mg { char z[372]; char m[4]; }; Mg mg __asm__("lbl_01551208");\nextern "C" { void* fn_00b89d40(void*, u32, u32); u32 fn_00b896ec(void*); }\nvoid* f(u32 s, u32 n) { void* r = fn_00b89d40(mg.m, s, n); if (!r) { fn_00c6b7a8(fn_00c61740(co, "[mx] (error) local memory allocation failure")); fn_00c6b7a8(fn_00c6c998(fn_00c61740(fn_00c61740(co, "\\t"), "total size = "), fn_00b896ec(mg.m))); fn_00c6b7a8(fn_00c6c998(fn_00c61740(fn_00c61740(co, "\\t"), "req size = "), s)); fn_00c6b7a8(fn_00c6c998(fn_00c61740(fn_00c61740(co, "\\t"), "req align = "), n)); } return r; }')
  P.append(P[-1].replace('if (!r) {','if (r) return r; {'))
C('00b7bf50','jj',*P)
AS='#define ASS(e, fl, ln) fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(co, "************Debug assertion Failure************\\n"), "Equation [ "), e " ]\\n"), "File [ "), fl), " ]\\n"), "Line [ "), ln), " ]\\n")\n'
P=[]
CP='d.b4 = s->b4; d.b5 = s->b5; d.b21 = s->b21; d.b20 = s->b20; d.w8 = s->w8; d.w12 = s->w12; d.h16 = s->h16; d.h18 = s->h18;'
SS='struct Sf { u32 x; u8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; };\nstruct Pp { u32 z[24]; u32 z2[2]; Sf* a[4]; };\nstruct T { u32 z[23]; Pp* p; u32 z3[%d]; Sf s[4]; };\n'%((696-96)//4)
for ck in ('if (!(i < 4)) { ASS("index < CELL_GCM_MRT_MAXCOUNT", "d:/project", 2565); for (;;) {} }','if (i >= 4) { ASS("index < CELL_GCM_MRT_MAXCOUNT", "d:/project", 2565); for (;;) {} }'):
 for b in ('if (s) { Sf& d = t->s[i]; %s t->p->a[i] = &d; } else t->p->a[i] = 0;'%CP,'if (!s) { t->p->a[i] = 0; return; } Sf& d = t->s[i]; %s t->p->a[i] = &d;'%CP,'if (s) { Sf& d = t->s[i]; d.b4 = s->b4; d.b5 = s->b5; d.w8 = s->w8; d.w12 = s->w12; d.h16 = s->h16; d.h18 = s->h18; d.b20 = s->b20; d.b21 = s->b21; t->p->a[i] = &d; } else t->p->a[i] = 0;','if (s) { t->s[i] = *s; t->p->a[i] = &t->s[i]; } else t->p->a[i] = 0;'):
  P.append(SA+LX+AS+SS+'void f(T* t, u32 i, const Sf* s) { %s %s }'%(ck,b))
C('00b7b0e8','P1TjPK2Sf',*P)
P=[]
V7='struct It { u32 v, i; }; struct Tb { u32 z; char (*a)[16]; u32 n; inline void* at(u32 i) { if (!(i < n)) { ASS("index < m_RegisterNum", "../mxlib/mxlib/mx_fpconstregister.h", 33); if (dbg) for (;;) {} } return a[i]; } };\nstruct D { u32 z0[2]; u32 w8; u32 z12; u32 w16; u32 z20[5]; u32 z40; It* b; It* e; }; struct A { u32 z[30]; Tb* t; }; struct B { u32 z[5]; void* p; };\nextern "C" void fn_00bce130(void*, u32, u32, u32, void*);\n'
for it_ in ('for (It* p = d->b; p != d->e; p++)','for (It *p = d->b, *e = d->e; p != e; ++p)','It* e = d->e; for (It* p = d->b; e != p; p++)'):
 for bd in ('fn_00bce130(b->p, d->w8, p->v, d->w16, a->t->at(p->i));','u32 i = p->i; u32 v = p->v; void* q = a->t->at(i); fn_00bce130(b->p, d->w8, v, d->w16, q);'):
  P.append(SA+LX+AS+'extern bool dbg __asm__("lbl_01432791");\n'+V7+'void f(A* a, B* b, D* d) { %s { %s } }'%(it_,bd))
C('00b7c474','P1AP1BP1D',*P)
P=[]
EX='extern "C" { int fn_00bce050(void*, void*, u32*); void* fn_00bcdfc0(void*, u32); void* fn_00bcdfd0(void*, void*); int fn_00bcdfe0(void*, void*); int fn_00bce000(void*, void*); const char* fn_00bcdff0(void*, void*); u32 fn_00bce060(void*, void*); }\nstatic inline u32 al(u32 x) { return (x + 15) & ~15; }\n'
for sm in ('u32 q = r / 3; int m = r - q * 3; k += q + (m != 0);','u32 q = r / 3; k += q; if (r % 3) k++;','k += r / 3 + (r % 3 ? 1 : 0);','u32 q = r / 3; q += (r % 3) ? 1 : 0; k += q;'):
 for lp in ('for (void* p = fn_00bcdfc0(o, 4109); p; p = fn_00bcdfd0(o, p)) { if (fn_00bcdfe0(o, p) == 0) continue; if (fn_00bce000(o, p) != 4102) continue; const char* s = fn_00bcdff0(o, p); if (!s) continue; if (*s != 67) continue; u32 r = fn_00bce060(o, p); %s }','for (void* p = fn_00bcdfc0(o, 4109); p; p = fn_00bcdfd0(o, p)) { if (fn_00bcdfe0(o, p) && fn_00bce000(o, p) == 4102) { const char* s = fn_00bcdff0(o, p); if (s && *s == 67) { u32 r = fn_00bce060(o, p); %s } } }'):
  P.append(SA+EX+'u32 f(void* o) { u32 a, n; fn_00bce050(o, &a, &n); u32 k = 0; %s return al(al(n) + al(k * 8 + 28)); }'%(lp%sm))
  P.append(P[-1].replace('u32 r = fn','int r = fn').replace('al(k * 8 + 28)','al(k * 8 + 32)').replace('u32 fn_00bce060','int fn_00bce060'))
C('00b5d4d8','Pv',*P)
if __name__=='__main__': main()
