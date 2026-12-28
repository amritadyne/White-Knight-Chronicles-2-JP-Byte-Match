#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() { p = 0; } Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) fn_00b2decc(p); } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; u32 n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() {} void z() { cap = 0; n = 0; d = 0; } ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } void cl() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); n = 0; } } void rsv(u8 m) { if (m < cap) return; T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; } T& operator[](int i) { return d[i]; } }; template <class T> struct Ar_k1 { u32 cap; u32 n; T* d; Ar_k1() {} void z() { cap = 0; n = 0; d = 0; } ~Ar_k1() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } void cl() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); n = 0; } } void rsv(u8 m) { if (m < cap) return; T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u8 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; s8 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { void fn_00b2ac1c(void*, u32); void fn_00b2a538(void*); void fn_00bc8190(void*); void* fn_00bc8b30(u32); u32 fn_00b308b8(); u32 fn_00b308c4(); void fn_00b2a5f0(void*, u32, u32, u32, u64*, u32, u32); } extern u64 gv_nm;
struct Gs { int c; int b; }; extern Gs gv_a;
static inline void fr(void* p, u32 n) { if (p) { gv_a.b -= n; gv_a.c--; fn_00b2e380(p, n); } }
struct Mb { void* p; u32 n; void clr() { fr(p, n); p = 0; } ~Mb() { if (p) fr(p, n); } };
struct El { int a, b; void* p; u32 n; int w[8]; ~El() { fr(p, n); } };
union Ky { struct { u16 i; u16 g; }; int w; };
struct Nd { Nd() { p = 0; a.z(); n = 0; *(volatile u8*)this = 0; id = (-1); a.rsv(6); } u8 st; u8 fl; u16 g; Ar_k1<El> a; void* p; u32 n; int id; int w[3]; void rs() { st = 0; g = 0; id = -1; fr(p, n); p = 0; a.cl(); } };
inline void* operator new(unsigned int, void* p) throw() { return p; }
struct Pl { void* operator new(unsigned int n) { return fn_00bc8b30(n); } void operator delete(void* p) { fn_00bc8190(p); } Pl() { a = fn_00b308b8(); u64 nm = gv_nm; u32 q = fn_00b308c4(); fn_00b2a5f0(x, a, 32, 3, &nm, q, 16); c = 0; for (int i = 0; i < 128; i++) fl[i] = i; } int a, b; char x[768]; Nd e[128]; u16 c; u16 fl[128]; bool z; u16 lst; Nd* at2(u16 i) { Nd* r = 0; if (i <= 127) r = &e[i]; return r; } Nd* at(Ky k) { Nd* r = 0; if (k.i <= 127) r = &e[k.i]; return r; } void put(u16 k) { if (0xffff != k && 0 != c) { c--; fl[c] = k; } else __asm__ volatile ("tw 31,1,1"); } };
static inline Pl* mk() { return (new Pl); }
void f(Pl** h) { Pl* p = mk(); *h = p; p->z = false; }
void stub_end() {}
// as ._Z1fPP2Pl 00b28360
