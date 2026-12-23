extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Vc { u32 n, m; };
struct T { int z[3]; void* nm; int y; Vc v; };
extern "C" { static __attribute__((noinline)) void stub_00b112d0(void* a, int b) { __asm__ volatile ("" :  : "r"(a), "r"(b) : "memory"); } }

extern char stub_o[];
extern char stub_a[];
extern char stub_b[];
extern char stub_c[];
extern char stub_d[];
struct A { int z; u32 n; T** d; };
extern "C" { void* fn_00c61740(void*, const void*); void fn_00c6b7a8(void*); }
#define P(x) fn_00c61740(stub_o, x)
static inline void ind(int n) { if (n <= 64) for (int i = 0; i < n; i++) P(stub_a); }
extern "C" void fn_00b1154c(T* t, int n) { ind(n); fn_00c6b7a8(fn_00c61740(P(stub_b), t->nm)); ind(n); fn_00c6b7a8(P(stub_c)); n++; A& a = *(A*)&t->y; for (u32 i = 0; i < a.n; i++) stub_00b112d0(a.d[i], n); n--; ind(n); fn_00c6b7a8(P(stub_d)); }
// as .fn_00b1154c 00b1154c
