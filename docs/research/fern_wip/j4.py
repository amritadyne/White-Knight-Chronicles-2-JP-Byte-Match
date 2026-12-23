import j3; from fam import *; import fam, re
from j2 import NW
o3=dict(j3.F); F.clear()
for l,s in o3['00b5a74c']:
    if l[0]=='2': F.setdefault('00b5a74c',[]).append((l,s.replace('fn_00b7e84c(void*, void**, void*, void*, K2, u8)','fn_00b7e84c(void*, void**, void*, K2, u8)').replace('&t->a, y, y, q','&t->a, y, q')))
for l,s in o3['00af7824']:
    t=s.replace('"r"(b)','"r"(&b)')
    F.setdefault('00af7824',[]).append((l,t))
    F['00af7824'].append((l+'x',re.sub(r'extern "C" \{ static __attribute__\(\(noinline\)\) Rx\* fn_00af73a0.*\n','extern "C" { Rx* stub_x(void*, const Op&); static __attribute__((noinline)) Rx* fn_00af73a0(void* a, const Op& b) { Rx* r = stub_x(a, b); stub_any(); return r; } }\n',t)))
ad('00b4b13c','._Z1fPvS_S_S_S_','struct stub_B { int z[8]; stub_B(void*, void*, void*, void*); virtual ~stub_B(); };\nextern "C" void fn_00b6b01c(void*, void*, void*, void*, void*);\nstruct T : stub_B { %s T(void* a, void* b, void* c, void* d) : stub_B(a, b, c, d) {} virtual ~T(); };\nT* f(void*, void* a, void* b, void* c, void* d) { return new T(a, b, c, d); }'%NW)
SC='''static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
'''
MM='struct Mx { u32 h; void lock() { sc4(h, 0, 102); } void unlock() { sc3(h, 104); } };\nstruct Cv { u32 h; void all() { sc3(h, 108); } };\n'
ad('00aee648','._Z1fP1T',*[SC+MM+'struct T;\nextern "C" void fn_00aee590(T*, %s);\nstruct T { int z; Rx* r; int y[6]; Mx m; Cv c; int x; bool b; };\nvoid f(T* t) { %s t->m.unlock(); t->m.lock(); t->b = true; t->c.all(); t->m.unlock(); }'%(ty,b) for ty,b in (('Rx*','{ Op o(t->r); fn_00aee590(t, o.p); }'),('Rx*','Rx* p = t->r; { Op o(p); fn_00aee590(t, p); }'),('Rx*','Rx* p = t->r; if (p) fn_00b2df78(p); fn_00aee590(t, p); if (p) fn_00b2decc(p);'))])
for x in ('00b33b98','00b33c7c'):
    ad(x,'._Z1fP1T',SC+'extern "C" { void fn_0105af48(void*); int fn_0105b1c8(void*); int fn_00bcc1d0(const char*, ...); extern const char sE[]; }\nstruct Pl { int z; void* p; int y[2]; bool own; u32 n; ~Pl() { if (own) fn_00b2e380(p, n); } };\nstruct T { Pl a; int z[2]; int b[6]; int c[6]; int d[2]; int e[3]; u32 h; };\nstruct T2 : T { ~T2() { sc3(h, 91); fn_0105af48(d); fn_0105af48(e); fn_0105b1c8(b); int r = fn_0105b1c8(c); if (r) fn_00bcc1d0(sE, r); } };\nvoid f(T* t) { ((T2*)t)->~T2(); }')
ad('00b33dfc','._Z1fP1Tjj',*['''struct E { u32 p; E* q; bool u; E() : p(0), q(0), u(false) {} };
struct T { E* e; char* c; char* m; u32 sz; bool own; u32 tot; T(u32 a, u32 n); };
static inline u32 al(u32 x) { return (x + 127) & ~127; }
void f(T* t, u32 a, u32 n) { %s }'''.replace('bool u;','bool u;')%b for b in ('u32 s = al(a); u32 h = al(n * 12); u32 k = al(h + n * s); t->tot = k; char* p = (char*)fn_00b2e4dc(k, 128); t->m = p; t->c = p; t->own = true; t->e = (E*)n; t->sz = a; p += h; for (u32 i = 0; i < n; i++) { E* e = (E*)t->m + i; e->p = (u32)(p + i * a); e->u = 0; e->q = 0; } if (t->m + t->tot < p + (n - 1) * a + a) __asm__ volatile ("tw 31,1,1");',)])
VE='#include <altivec.h>\nstruct V4 { vector float v; V4() {} V4(const V4& o) : v(o.v) {} V4& operator=(const V4& o) { v = o.v; return *this; } };\nstruct E { u32 a, b; V4 x, y, z; };\n'
for i,cl in enumerate(('void rs(u32 m) { if (m != n) { if (p) { fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } ','void rs(u32 m) { if (m == n) return; if (p) { fn_00b2e380(p, n * sizeof(T)); n = 0; p = 0; } p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } ')):
  for j,b in enumerate(('u32 k = s->n; if (k) { Pn<E>& a = t->a; a.rs(k); for (u32 i = 0; i < s->n; i++) a.p[i] = s->p[i]; }','if (s->n) { t->a.rs(s->n); for (u32 i = 0; i < s->n; i++) t->a.p[i] = s->p[i]; }','if (s->n) { t->a.rs(s->n); u32 k = s->n; const E* e = s->p; E* d = t->a.p; for (u32 i = 0; i < k; i++) d[i] = e[i]; }')):
    ad('00af875c','._Z1fP1TP1S',VE+'struct S { int z; u32 n; E* p; };\nstruct T { int z[70]; Pn<E> a; };\nvoid f(T* t, S* s) { '+b+' }',p=PF.replace('T* p; u32 n; Pn()','T* p; u32 n; '+cl+'Pn()'))
Q8='struct Q8 { int a, b; };\nextern "C" { void fn_01059308(u32); void fn_01059408(u32); void fn_00bcdc40(u32); }\n'
ad('00b31514','._Z1fP1T',Q8+'struct T { u32 h; Pn<Q8> a[2]; ~T() { fn_01059308(h); fn_01059408(h); fn_00bcdc40(h); } };\nvoid f(T* t) { t->~T(); }',Q8+'struct T { u32 h; Pn<Q8> a, b; ~T() { fn_01059308(h); fn_01059408(h); fn_00bcdc40(h); } };\nvoid f(T* t) { t->~T(); }')
LK='extern "C" { extern u32 lk[]; void fn_0105b108(void*); void fn_0105b068(void*); }\nstruct Hx { int z[3]; u32 n; int c; void ar() { fn_0105b108(lk); c++; fn_0105b068(lk); } };\nstruct Hp { Hx* p; Hp() : p(0) {} ~Hp() { rel(); } void rel() { if (p) { fn_00b2f4a0(p); p = 0; } } Hp& operator=(const Hp& o) { if (&o != this) { rel(); p = o.p; if (p) p->ar(); } return *this; } };\n#define TR __asm__ volatile ("tw 31,1,1")\nstruct T { u32 a, b, c, d; Hp h; %s };\n'
B=('if (s >= o.p->n) { TR; return; } if (!n) n = o.p->n - s; u32 e = s + n; if (e > o.p->n) { TR; return; } %s','u32 m = o.p->n; if (m <= s) { TR; return; } if (n == 0) n = m - s; u32 e = n + s; if (m < e) { TR; return; } %s','u32 m = o.p->n; if (m <= s) { TR; return; } u32 e; if (n == 0) { e = m - s + s; } else e = n + s; if (m < e) { TR; return; } %s')
for k,b in enumerate(B):
  for j,bb in enumerate(('h = o; b = s; c = e; d = b; a = s;','h = o; a = s; b = s; c = e; d = b;')):
    ad('00b2f5a8','._ZN1T1fERK2Hpjj',LK%'void f(const Hp& o, u32 s, u32 n);'+'void T::f(const Hp& o, u32 s, u32 n) { '+b%bb+' }')
    ad('00b2f978','._ZN1TC1ERK2Hpjj',LK%'T(const Hp& o, u32 s, u32 n);'+'T::T(const Hp& o, u32 s, u32 n) { '+b%bb+' }')
if __name__=='__main__': main()
