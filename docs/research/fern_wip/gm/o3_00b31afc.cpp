#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; s8 n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { s8 cap; u8 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u8 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](s8 i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (n == m) return; clr(); if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](s8 i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; s8 m = fn_00bc8710(s) + 1; n = m; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; int m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Q8 { int a, b; };
extern "C" { void fn_01059308(u32); void fn_01059408(u32);  }
extern "C" { void* fn_00bcdf30(u32, u32); int fn_01059228(int, u32, void*, void*, u32, int, const void*, int, u64, u64, u64, u64, u64, u64); int fn_01059208(void*, void*, void*); extern void* g_01550c28; extern const u8 lbl_011be358[]; }
struct Bz { void* h; Bz() {} ~Bz() {} };
struct T { void* h; Pn<Q8> a[2]; bool b20, b21; u32 m24; T(); };
T::T() { h = fn_00bcdf30(128, 272); b20 = false; b21 = false; a[0].rs(16); a[1].rs(16); m24 = 0; u32 at[128]; fn_01059228(3, 0x310000, at, a[0].p, 128, 2, lbl_011be358, 5, 1, 0, 1, 0, 256, 0); if (fn_01059208(g_01550c28, h, at) == 0) b20 = true; }
// as ._ZN1TC1Ev 00b31afc
// as ._ZN1TC2Ev 00b318fc
