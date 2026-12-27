#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00b31afc { stub_C_00b31afc(); virtual ~stub_C_00b31afc(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b31afc;
struct Op_00b31afc { Rx_00b31afc* p; Op_00b31afc(Rx_00b31afc* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b31afc() : p(0) {} Op_00b31afc(const Op_00b31afc& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b31afc() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b31afc& operator=(const Op_00b31afc& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b31afc { void* p; s8 n; Of_00b31afc(const Of_00b31afc& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b31afc() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b31afc> struct Ar_00b31afc { s8 cap; u8 n; T_00b31afc* d; Ar_00b31afc() : cap(0), n(0), d(0) {} ~Ar_00b31afc() { if (d) { for (u8 i = 0; i < n; i++) d[i].~T_00b31afc(); fn_00b2e380(d, cap * sizeof(T_00b31afc)); d = 0; cap = 0; n = 0; } } T_00b31afc& operator[](s8 i) { return d[i]; } };
template <class T_00b31afc> struct Pn_00b31afc { T_00b31afc* p; u32 n; Pn_00b31afc() : p(0), n(0) {} ~Pn_00b31afc() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b31afc)); p = 0; n = 0; } void rs(u32 m) { if (n == m) return; clr(); if (m) { p = (T_00b31afc*)fn_00b2e4dc(m * sizeof(T_00b31afc), 16); n = m; } } T_00b31afc& operator[](s8 i) { return p[i]; } };
template <int K> struct Kt_00b31afc { char c[K]; };
struct Bf_00b31afc { u32 n; char* p; Bf_00b31afc() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; s8 m = fn_00bc8710(s) + 1; n = m; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; fn_00bc87a0(q, s); return q; } Bf_00b31afc(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b31afc() { char* q = p; int m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Q8_00b31afc { int a, b; };
extern "C" { void fn_01059308(u32); void fn_01059408(u32);  }
extern "C" { void* fn_00bcdf30(u32, u32); int fn_01059228(int, u32, void*, void*, u32, int, const void*, int, u64, u64, u64, u64, u64, u64); int fn_01059208(void*, void*, void*); extern void* g_01550c28; extern const u8 lbl_011be358[]; }
struct Bz_00b31afc { void* h; Bz_00b31afc() {} ~Bz_00b31afc() {} };
struct T_00b31afc { void* h; Pn_00b31afc<Q8_00b31afc> a[2]; bool b20, b21; u32 m24; T_00b31afc(); };
T_00b31afc::T_00b31afc() { h = fn_00bcdf30(128, 272); b20 = false; b21 = false; a[0].rs(16); a[1].rs(16); m24 = 0; u32 at[128]; fn_01059228(3, 0x310000, at, a[0].p, 128, 2, lbl_011be358, 5, 1, 0, 1, 0, 256, 0); if (fn_01059208(g_01550c28, h, at) == 0) b20 = true; }
// as ._ZN10T_00b31afcC1Ev 00b31afc
// as ._ZN10T_00b31afcC2Ev 00b318fc
