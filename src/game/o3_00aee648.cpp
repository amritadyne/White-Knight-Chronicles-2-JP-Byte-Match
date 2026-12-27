extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00aee648 { stub_C_00aee648(); virtual ~stub_C_00aee648(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00aee648;
struct Op_00aee648 { Rx_00aee648* p; Op_00aee648(Rx_00aee648* q) : p(q) { if (p) fn_00b2df78(p); } Op_00aee648() : p(0) {} Op_00aee648(const Op_00aee648& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00aee648() { if (p) { fn_00b2decc(p); p = 0; } } Op_00aee648& operator=(const Op_00aee648& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00aee648 { void* p; int n; Of_00aee648(const Of_00aee648& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00aee648() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00aee648> struct Ar_00aee648 { u32 cap; u32 n; T_00aee648* d; Ar_00aee648() : cap(0), n(0), d(0) {} ~Ar_00aee648() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00aee648(); fn_00b2e380(d, cap * sizeof(T_00aee648)); d = 0; cap = 0; n = 0; } } T_00aee648& operator[](int i) { return d[i]; } };
template <class T_00aee648> struct Pn_00aee648 { T_00aee648* p; u32 n; Pn_00aee648() : p(0), n(0) {} ~Pn_00aee648() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00aee648)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00aee648)); p = 0; n = 0; if (m) { p = (T_00aee648*)fn_00b2e4dc(m * sizeof(T_00aee648), 16); n = m; } } T_00aee648& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00aee648 { char c[K]; };
struct Bf_00aee648 { u32 n; char* p; Bf_00aee648() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00aee648(const char* s) : n(0) { p = dup(s, n); } ~Bf_00aee648() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct T_00aee648;
extern "C" { static __attribute__((noinline)) void fn_00aee590(T_00aee648* a, Rx_00aee648* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); } }
struct T_00aee648 { int z; Rx_00aee648* r; int y[6]; u32 m; u32 c; int x; bool b; };
void f_00aee648(T_00aee648* t) { { Op_00aee648 o(t->r); fn_00aee590(t, o.p); } sc3(t->m, 104); sc4(t->m, 0, 102); t->b = true; sc3(t->c, 108); sc3(t->m, 104); }
// as ._Z10f_00aee648P10T_00aee648 00aee648
