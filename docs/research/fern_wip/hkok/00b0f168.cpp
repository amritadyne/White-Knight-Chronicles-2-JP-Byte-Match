extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct S; typedef S& (*M)(S&);
struct O; 
extern "C" { S& fn_00c61740(S&, const char*); S& fn_00c6b7a8(S&); S& fn_00c6c998(S&, u32); extern S cout_; extern const char s1[], s2[], s3[], s4[], s5[]; }
extern "C" { static __attribute__((noinline)) void stub_00b0ea00(void* p, int n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); } }
static inline void ind(int n) { if (n <= 64) for (int i = 0; i < n; i++) fn_00c61740(cout_, s2); }
struct A { int c; int n; void** d; };
struct T { int z[3]; const char* nm; int v; A a; };
extern "C" void fn_00b0f168(T* t, int n) { ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s1), t->nm)); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s3)); n++; ind(n); fn_00c6b7a8(fn_00c6c998(fn_00c61740(cout_, s4), t->v)); A& a = t->a; int k = a.n; for (int i = 0; i != k; i++) stub_00b0ea00(a.d[i], n); n--; ind(n); fn_00c6b7a8(fn_00c61740(cout_, s5)); }
// as .fn_00b0f168 00b0f168
