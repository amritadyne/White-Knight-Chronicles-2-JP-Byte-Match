extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { int rc; stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { void set(char* q, u32 m) { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); p = q; n = m; } bool asg(const char* s) { if (!s) return false; u32 m = fn_00bc8710(s) + 1; void* q = fn_00b2e4dc(m, 8); if (!q) return false; fn_00bc87a0((char*)q, s); set((char*)q, m); return true; } u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Rd { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void en(); virtual void lv(); virtual int kd(); virtual int v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual int v13(); virtual const char* st(); virtual int v15(); virtual int v16(); virtual int v17(); };
struct B0 : stub_C { Bf b; B0() {} virtual ~B0(); };
struct B1 : B0 { B1() {} virtual ~B1(); };
struct Ob : B1 { Ar<Op> a; Ob() {} virtual ~Ob(); };
struct Px { char x[8]; u32 a; int b_, c_; u32 b; };
extern "C" { static __attribute__((noinline)) Px* fn_00b16bcc(void* a, Rd* b, int c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); return 0; } }
extern "C" { void fn_00c6e834(void*, const Op&); void fn_00c6e698(void*, const Op&); }
struct Mm { char x[24]; Ar<Op> a; };
static inline bool ok(Px* p) { return p->a || p->b; }
void f(void* t, Rd* r, Mm* m) { Ob* o = new Ob; o->b.asg(r->st()); r->en(); while (r->nx(0)) { switch (r->kd()) { case 26: { Rx* p_ = (Rx*)fn_00b16bcc(t, r, 1); Px* p = (Px*)p_; if (p && (p->a || p->b)) fn_00c6e834(&o->a, Op((Rx*)p)); break; } } } r->lv(); fn_00c6e698(&m->a, Op((Rx*)o)); }
// as ._Z1fPvP2RdP2Mm 00b1c454
