extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b2afc8 { stub_C_00b2afc8(); virtual ~stub_C_00b2afc8(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b2afc8;
struct Op_00b2afc8 { Rx_00b2afc8* p; Op_00b2afc8(Rx_00b2afc8* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b2afc8() : p(0) {} Op_00b2afc8(const Op_00b2afc8& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b2afc8() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b2afc8& operator=(const Op_00b2afc8& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b2afc8 { void* p; int n; Of_00b2afc8(const Of_00b2afc8& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b2afc8() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b2afc8> struct Ar_00b2afc8 { u32 cap; u32 n; T_00b2afc8* d; Ar_00b2afc8() : cap(0), n(0), d(0) {} ~Ar_00b2afc8() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b2afc8(); fn_00b2e380(d, cap * sizeof(T_00b2afc8)); d = 0; cap = 0; n = 0; } } T_00b2afc8& operator[](int i) { return d[i]; } };
template <class T_00b2afc8> struct Pn_00b2afc8 { T_00b2afc8* p; u32 n; Pn_00b2afc8() : p(0), n(0) {} ~Pn_00b2afc8() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b2afc8)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b2afc8)); p = 0; n = 0; if (m) { p = (T_00b2afc8*)fn_00b2e4dc(m * sizeof(T_00b2afc8), 16); n = m; } } T_00b2afc8& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b2afc8 { char c[K]; };
struct Bf_00b2afc8 { u32 n; char* p; Bf_00b2afc8() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b2afc8(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b2afc8() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { int fn_01059308(u32); int fn_01059408(u32); int fn_010591e8(u32); }
#define TR __asm__ volatile ("tw 31,1,1")
struct W_00b2afc8 { int z; u32 h, g; int y[186]; void* p; u32 n; int x[2]; void* q; u32 m; int w; void st() { if (p) { int r = fn_01059308(h); if (r) TR; r = fn_01059408(h); if (r) TR; fn_010591e8(g); if (r) TR; fn_00b2e380(p, n); p = 0; n = 0; } } ~W_00b2afc8() { if (q) { fn_00b2e380(q, m); q = 0; } } };
struct T_00b2afc8 { u32 n; int z[2]; W_00b2afc8* d; };
void f_00b2afc8(T_00b2afc8* t) { if (t->d) { for (u32 i = 0; i < t->n; i++) { t->d[i].st(); if (t->d[i].q) { fn_00b2e380(t->d[i].q, t->d[i].m); t->d[i].q = 0; } } fn_00b2e380(t->d, t->n * sizeof(W_00b2afc8)); t->d = 0; } }
// as ._Z10f_00b2afc8P10T_00b2afc8 00b2afc8
