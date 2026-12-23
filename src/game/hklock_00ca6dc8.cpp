extern "C" void stub_any();
#include "wkc2.h"
template <class T_00ca6dc8> struct Ar_00ca6dc8 { T_00ca6dc8* d; int n; int cap; T_00ca6dc8& operator[](int i) { return d[i]; } };
struct Mm_00ca6dc8 { u32 f_0; };
extern __thread Mm_00ca6dc8 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
struct P_00ca6dc8 { int size; int cur; Ar_00ca6dc8<void*> a; };
struct PP_00ca6dc8 { int z[2]; P_00ca6dc8* p; };
static inline void clr(Ar_00ca6dc8<void*>& a) { if (a.cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, a.d, (a.cap & 0x3fffffff) * 4, 24); a.d = 0; a.n = 0; a.cap = (a.cap & 0x40000000) | 0x80000000; }
static inline void clr2(Ar_00ca6dc8<void*>& a) { if (a.cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, a.d, (a.cap & 0x3fffffff) * 4, 24); a.cap = (a.cap & 0x40000000) | 0x80000000; a.d = 0; a.n = 0; }
static inline void clr3(Ar_00ca6dc8<void*>& a) { if (a.cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, a.d, (a.cap & 0x3fffffff) * 4, 24); u32 f = a.cap & 0x40000000; a.d = 0; a.n = 0; a.cap = f | 0x80000000; }
extern "C" void fn_00ca6dc8(PP_00ca6dc8* q) { P_00ca6dc8* p = q->p; Ar_00ca6dc8<void*>& a = p->a; for (int i = 0; i < a.n; i++) fn_00c8f930(tls_00bdd1b0_0.f_0, a[i], p->size, 1); clr(a); p->cur = p->size; }
// as .fn_00ca6dc8 00ca6dc8
