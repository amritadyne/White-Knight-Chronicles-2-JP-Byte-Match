extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00aed0c8 { stub_C_00aed0c8(); virtual ~stub_C_00aed0c8(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00aed0c8;
struct Op_00aed0c8 { Rx_00aed0c8* p; Op_00aed0c8(Rx_00aed0c8* q) : p(q) { if (p) fn_00b2df78(p); } Op_00aed0c8() : p(0) {} Rx_00aed0c8* g() const { return p; } bool operator!() const { return p == 0; } Op_00aed0c8(const Op_00aed0c8& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00aed0c8() { if (p) { fn_00b2decc(p); p = 0; } } Op_00aed0c8& operator=(const Op_00aed0c8& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00aed0c8 { void* p; int n; Of_00aed0c8(const Of_00aed0c8& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00aed0c8() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00aed0c8> struct Ar_00aed0c8 { u32 cap; u32 n; T_00aed0c8* d; Ar_00aed0c8() : cap(0), n(0), d(0) {} ~Ar_00aed0c8() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00aed0c8(); fn_00b2e380(d, cap * sizeof(T_00aed0c8)); d = 0; cap = 0; n = 0; } } T_00aed0c8& operator[](int i) { return d[i]; } };
template <class T_00aed0c8> struct Pn_00aed0c8 { T_00aed0c8* p; u32 n; Pn_00aed0c8() : p(0), n(0) {} ~Pn_00aed0c8() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00aed0c8)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00aed0c8)); p = 0; n = 0; if (m) { p = (T_00aed0c8*)fn_00b2e4dc(m * sizeof(T_00aed0c8), 16); n = m; } } T_00aed0c8& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00aed0c8 { char c[K]; };
struct Bf_00aed0c8 { u32 n; char* p; Bf_00aed0c8() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00aed0c8(const char* s) : n(0) { p = dup(s, n); } ~Bf_00aed0c8() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct G_00aed0c8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual Rx_00aed0c8* mk(const char*, const char*); };
extern "C" { extern G_00aed0c8* gg; extern char s1[], s2[]; }
struct T_00aed0c8 { int z[17]; Op_00aed0c8 h; };
Op_00aed0c8 f_00aed0c8(T_00aed0c8* t) { Op_00aed0c8& h = t->h; if (!h) h = Op_00aed0c8(gg->mk(s1, s2)); return h; }
// as ._Z10f_00aed0c8P10T_00aed0c8 00aed0c8
