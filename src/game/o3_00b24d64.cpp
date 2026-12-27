extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b24d64 { stub_C_00b24d64(); int zz; virtual ~stub_C_00b24d64(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b24d64;
struct Op_00b24d64 { Rx_00b24d64* p; Op_00b24d64(Rx_00b24d64* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b24d64() : p(0) {} Op_00b24d64(const Op_00b24d64& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b24d64() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b24d64& operator=(const Op_00b24d64& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b24d64 { void* p; int n; Of_00b24d64(const Of_00b24d64& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b24d64() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b24d64> struct Ar_00b24d64 { u32 cap; u32 n; T_00b24d64* d; Ar_00b24d64() : cap(0), n(0), d(0) {} ~Ar_00b24d64() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b24d64(); fn_00b2e380(d, cap * sizeof(T_00b24d64)); d = 0; cap = 0; n = 0; } } T_00b24d64& operator[](int i) { return d[i]; } };
template <class T_00b24d64> struct Pn_00b24d64 { T_00b24d64* p; u32 n; Pn_00b24d64() : p(0), n(0) {} ~Pn_00b24d64() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b24d64)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b24d64)); p = 0; n = 0; if (m) { p = (T_00b24d64*)fn_00b2e4dc(m * sizeof(T_00b24d64), 16); n = m; } } T_00b24d64& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b24d64 { char c[K]; };
static inline char* cp(char* q, const char* s) { fn_00bc87a0(q, s); return q; }
struct Al_00b24d64 { u32 n; Al_00b24d64() : n(0) {} char* dup(const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; return (char*)cp(q, s); } };
struct Bf_00b24d64 { Al_00b24d64 a; char* p; Bf_00b24d64(const char* s) { p = a.dup(s); } ~Bf_00b24d64() { char* q = p; u32 m = a.n; if (q && m) fn_00b2e380(q, m); p = 0; a.n = 0; } };
struct L1_00b24d64 : stub_C_00b24d64 { Bf_00b24d64 n; L1_00b24d64(const char* s) : n(s) {} virtual ~L1_00b24d64() {} };
struct N0_00b24d64 : L1_00b24d64 { N0_00b24d64(const char* s) : L1_00b24d64(s) {} virtual ~N0_00b24d64() {} };
struct T_00b24d64 : N0_00b24d64 { bool b; Ar_00b24d64<Op_00b24d64> c; T_00b24d64(const char* s, bool z); virtual ~T_00b24d64(); };
T_00b24d64::T_00b24d64(const char* s, bool z) : N0_00b24d64(s), b(z) {}
// as ._ZN10T_00b24d64C1EPKcb 00b24d64
