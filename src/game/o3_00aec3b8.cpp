extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00aec3b8 { stub_C_00aec3b8(); virtual ~stub_C_00aec3b8(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00aec3b8;
struct Op_00aec3b8 { Rx_00aec3b8* p; Op_00aec3b8(Rx_00aec3b8* q) : p(q) { if (p) fn_00b2df78(p); } Op_00aec3b8() : p(0) {} Op_00aec3b8(const Op_00aec3b8& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00aec3b8() { if (p) { fn_00b2decc(p); p = 0; } } Op_00aec3b8& operator=(const Op_00aec3b8& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00aec3b8 { void* p; int n; Of_00aec3b8(const Of_00aec3b8& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00aec3b8() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00aec3b8> struct Ar_00aec3b8 { u32 cap; u32 n; T_00aec3b8* d; Ar_00aec3b8() : cap(0), n(0), d(0) {} ~Ar_00aec3b8() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00aec3b8(); fn_00b2e380(d, cap * sizeof(T_00aec3b8)); d = 0; cap = 0; n = 0; } } T_00aec3b8& operator[](int i) { return d[i]; } };
template <class T_00aec3b8> struct Pn_00aec3b8 { T_00aec3b8* p; u32 n; Pn_00aec3b8() : p(0), n(0) {} ~Pn_00aec3b8() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00aec3b8)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00aec3b8)); p = 0; n = 0; if (m) { p = (T_00aec3b8*)fn_00b2e4dc(m * sizeof(T_00aec3b8), 16); n = m; } } T_00aec3b8& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00aec3b8 { char c[K]; };
struct Bf_00aec3b8 { u32 n; char* p; Bf_00aec3b8() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00aec3b8(const char* s) : n(0) { p = dup(s, n); } ~Bf_00aec3b8() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { static __attribute__((noinline)) void fn_00aeba40(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); } }
struct T_00aec3b8;
struct N_00aec3b8 { virtual void v0(); virtual void v1(); virtual void v2(T_00aec3b8*); virtual void v3(T_00aec3b8*); virtual void v4(Rx_00aec3b8*); };
struct Rx_00aec3b8 { int z[2]; N_00aec3b8* o; int y[4]; u32 n; void** c; void set(N_00aec3b8* q) { o = q; for (u32 i = 0; i < n; i++) { if (o) o->v4(this); fn_00aeba40(c[i], q); } } };
extern "C" void fn_00c5fde8(void*, const Op_00aec3b8&);
struct T_00aec3b8 { int z[2]; N_00aec3b8* o; int y[3]; int l[3]; };
void f_00aec3b8(T_00aec3b8* t, Rx_00aec3b8* r) { fn_00c5fde8(t->l, Op_00aec3b8(r)); r->set(t->o); if (t->o) t->o->v3(t); }
// as ._Z10f_00aec3b8P10T_00aec3b8P11Rx_00aec3b8 00aec3b8
