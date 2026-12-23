extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b1d034 { int rc; stub_C_00b1d034(); virtual ~stub_C_00b1d034(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b1d034;
struct Op_00b1d034 { Rx_00b1d034* p; Op_00b1d034(Rx_00b1d034* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b1d034() : p(0) {} Op_00b1d034(const Op_00b1d034& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b1d034() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b1d034& operator=(const Op_00b1d034& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b1d034 { void* p; int n; Of_00b1d034(const Of_00b1d034& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b1d034() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b1d034> struct Ar_00b1d034 { u32 cap; u32 n; T_00b1d034* d; Ar_00b1d034() : cap(0), n(0), d(0) {} ~Ar_00b1d034() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b1d034(); fn_00b2e380(d, cap * sizeof(T_00b1d034)); d = 0; cap = 0; n = 0; } } T_00b1d034& operator[](int i) { return d[i]; } };
template <class T_00b1d034> struct Pn_00b1d034 { T_00b1d034* p; u32 n; Pn_00b1d034() : p(0), n(0) {} ~Pn_00b1d034() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b1d034)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b1d034)); p = 0; n = 0; if (m) { p = (T_00b1d034*)fn_00b2e4dc(m * sizeof(T_00b1d034), 16); n = m; } } T_00b1d034& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b1d034 { char c[K]; };
struct Bf_00b1d034 { void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); } void asg(const char* s) { u32 m; char* q = dup(s, m); if (q) set(q, m); } u32 n; char* p; Bf_00b1d034() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b1d034(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b1d034() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Rd_00b1d034 { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void en(); virtual void lv(); virtual int kd(); virtual int v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual int v13(); virtual const char* st(); virtual int v15(); virtual int v16(); virtual int v17(); };
struct B0_00b1d034 : stub_C_00b1d034 { Bf_00b1d034 b; B0_00b1d034() {} virtual ~B0_00b1d034(); };
struct B1_00b1d034 : B0_00b1d034 { B1_00b1d034() {} virtual ~B1_00b1d034(); };
struct Ob_00b1d034 : B1_00b1d034 { Ar_00b1d034<Op_00b1d034> a; Ob_00b1d034() {} virtual ~Ob_00b1d034(); };
struct Px_00b1d034 { char x[8]; u32 a; int b_, c_; u32 b; };
extern "C" { static __attribute__((noinline)) Px_00b1d034* stub_fn_00b16bcc(void* a, Rd_00b1d034* b, int c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); return 0; } }
extern "C" { void fn_00c6e834(void*, const Op_00b1d034&); void fn_00c6e698(void*, const Op_00b1d034&); }
struct Mm_00b1d034 { char x[24]; Ar_00b1d034<Op_00b1d034> a; };
static inline bool ok(Px_00b1d034* p) { return p->a || p->b; }
void f_00b1d034(void* t, Rd_00b1d034* r, Mm_00b1d034* m) { Ob_00b1d034* o = new Ob_00b1d034; o->b.asg(r->st()); r->en(); while (r->nx(0)) { switch (r->kd()) { case 26: { Rx_00b1d034* p_ = (Rx_00b1d034*)stub_fn_00b16bcc(t, r, 8); Px_00b1d034* p = (Px_00b1d034*)p_; if (p && (p->a || p->b)) fn_00c6e834(&o->a, Op_00b1d034((Rx_00b1d034*)p)); break; } } } r->lv(); fn_00c6e698(&m->a, Op_00b1d034((Rx_00b1d034*)o)); }
// as ._Z10f_00b1d034PvP11Rd_00b1d034P11Mm_00b1d034 00b1d034
