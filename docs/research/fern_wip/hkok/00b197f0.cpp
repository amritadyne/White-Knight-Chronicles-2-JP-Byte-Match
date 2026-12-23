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
struct Bf { void set(char* q, u32 m) { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); p = q; n = m; } void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } } u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Rd { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void en(); virtual void lv(); virtual int kd(); virtual int v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual int v13(); virtual const char* st(); virtual int v15(); virtual int v16(); virtual int v17(); };
struct T { int x, y; Bf b; };
extern "C" { static __attribute__((noinline)) void fn_00b15a14(void* a, Rd* b, void* c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }
extern "C" { static __attribute__((noinline)) void fn_00b149d8(void* a, Rd* b, void* c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }
extern "C" { bool fn_00ae4d4c(Rd*, u16*, u16*, u16*); void fn_00ae4e2c(Rd*, u32); }
void f(void* t, Rd* r, T* o) { o->b.asg(r->st()); { u16 a, b, c; while (fn_00ae4d4c(r, &a, &b, &c)) { switch (a) { case 1: break; default: fn_00ae4e2c(r, c); break; } } } r->en(); while (r->nx(0)) { switch (r->kd()) { case 16: fn_00b15a14(t, r, o); break; case 18: fn_00b149d8(t, r, o); break; } } r->lv(); }
// as ._Z1fPvP2RdP1T 00b197f0
