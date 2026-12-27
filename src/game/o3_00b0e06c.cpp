// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
struct S_00b0e06c; extern "C" { S_00b0e06c& fn_00c61740(S_00b0e06c&, const char*); S_00b0e06c& fn_00c6b7a8(S_00b0e06c&);  }
extern S_00b0e06c cout_; extern const char s1[], s2[], s3[], s4[], s5[];
extern "C" { static __attribute__((noinline)) void stub_00b10a20(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); }
extern "C" { static __attribute__((noinline)) void stub_00b0fb68(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); } }
extern "C" { static __attribute__((noinline)) void stub_00b0f3a0(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); } } }
static inline void ind(int n) { if (n <= 64) for (int i = 0; i < n; i++) fn_00c61740(cout_, s2); }
struct Tx_00b0e06c { int z[3]; const char* nm; }; struct Ar_00b0e06c { u32 cap, n; Tx_00b0e06c** d; Tx_00b0e06c*& operator[](u32 i) { return d[i]; } }; struct T_00b0e06c { int z[3]; const char* nm; Ar_00b0e06c a; };
static inline void pr(Tx_00b0e06c* x, int n) { ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, "texProj "), x->nm)); }
extern "C" void fn(T_00b0e06c* t, int n) { ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s1), t->nm)); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s3)); n++; Ar_00b0e06c& a = ((T_00b0e06c*)t)->a; for (u32 i = 0; i < a.n; i++) { Tx_00b0e06c* x = a[i]; ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, "texProj "), x->nm)); } n--; ind(n); fn_00c6b7a8(fn_00c61740(cout_, s5)); }
// as .fn 00b0e06c
