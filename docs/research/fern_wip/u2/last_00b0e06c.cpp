// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
struct S; extern "C" { S& fn_00c61740(S&, const char*); S& fn_00c6b7a8(S&);  }
extern S cout_; extern const char s1[], s2[], s3[], s4[], s5[];
extern "C" { static __attribute__((noinline)) void stub_00b10a20(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); }
static __attribute__((noinline)) void stub_00b0fb68(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); }
static __attribute__((noinline)) void stub_00b0f3a0(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); } }
static inline void ind(int n) { if (n <= 64) for (int i = 0; i < n; i++) fn_00c61740(cout_, s2); }
struct Tx { int z[3]; const char* nm; }; struct Ar { u32 cap, n; Tx** d; Tx*& operator[](u32 i) { return d[i]; } }; struct T { int z[3]; const char* nm; Ar a; };
static inline void pr(Tx* x, int n) { ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, "texProj "), x->nm)); }
extern "C" void fn(T* t, int n) { ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s1), t->nm)); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s3)); n++; Ar& a = ((T*)t)->a; for (u32 i = 0; i < a.n; i++) { Tx* x = a[i]; ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, "texProj "), x->nm)); } n--; ind(n); fn_00c6b7a8(fn_00c61740(cout_, s5)); }
// as .fn 00b0e06c
