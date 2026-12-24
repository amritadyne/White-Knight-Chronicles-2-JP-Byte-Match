extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_0105b268(void*);
extern "C" int fn_0105b1c8(void*); extern "C" int fn_0105af48(void*);
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*); extern "C" int fn_0105b228(void*); extern "C" int fn_0105afa8(void*, int); extern "C" int fn_0105afe8(void*, void*);
struct Mx { u64 x[3]; bool b; void lock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af08(this, 0); } void unlock() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else fn_0105af28(this); } };
struct Sem { u32 h; bool b; void wait() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 0, 92); } void post() { if (!b) { __asm__ volatile ("tw 31,1,1"); } else sc4(h, 1, 94); } };
struct Cv { bool b; int c[2]; void sig() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b228(c); } void bc() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105b268(c); } void wt() { if (!b) { __asm__ volatile ("tw 31,1,1"); } fn_0105afa8(c, 0); } };
struct N { N* nx; }; struct M { u8 a, b; char x[102]; u32 c; int y; };
struct Sp { u32* p; u32 i, n; Sem s; Mx m; u32 get() { s.wait(); m.lock(); if (n <= i) { __asm__ volatile ("tw 31,1,1"); } u32 k = i++; u32 r = p[k]; m.unlock(); return r; } void put(u32 v) { m.lock(); p[--i] = v; m.unlock(); s.post(); } };
struct Lp { u32 v, c; N* hd; Sem s; Mx m; N* get() { s.wait(); if (hd == 0) { __asm__ volatile ("tw 31,1,1"); } m.lock(); N* r = hd; hd = hd->nx; m.unlock(); return r; } void put(N* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); } };
struct My { u64 x[3]; bool b; void ini() { b = false; } void fin() { if (b) fn_0105b1c8(this); } void fi() { if (b) fn_0105b1c8(this); b = false; } ~My() { if (b) fn_0105b1c8(this); b = false; } };
struct Sy { u32 h; bool b; void ini() { b = false; } void fin() { if (b) sc3(h, 91); } void fi() { if (b) sc3(h, 91); b = false; } ~Sy() { if (b) sc3(h, 91); b = false; } };
struct T { int a, b, c; Sy s; My m; void fi() { a = 0; c = 0; b = 0; m.fi(); s.fi(); } };
void f(T* t) { t->fi(); }
// as ._Z1fP1T 00b38774
