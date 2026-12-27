extern "C" void stub_any();
#include "wkc2.h"
template <class T_00fcdf68> struct Ar_00fcdf68 { T_00fcdf68* d; int n; int cap; T_00fcdf68& operator[](int i) { return d[i]; } };
struct Mm_00fcdf68 { u32 f_0; };
extern __thread Mm_00fcdf68 tls_00bdd1b0_0;
extern "C" { void fn_010574d4(void*, int, int); __attribute__((noinline)) void stub_00fce0c8(void*, u32, u32); void* fn_01057264(u32, int, int); void fn_01057194(u32, void*, int, int); }
struct T_00fcdf68 { u32* d; int n; int m; };
extern "C" void fn_00fcdf68(T_00fcdf68* t, int n) { u32* o = t->d; int m = t->m; int c = m + 1; t->d = (u32*)fn_01057264(tls_00bdd1b0_0.f_0, n * 12, 24); fn_010574d4(t->d, 255, n * 4); t->n = 0; t->m = n - 1; for (int i = 0; i < c; i++) if (o[i] != 0xffffffff) stub_00fce0c8(t, o[m + 1 + i], o[2 * m + 2 + i]); fn_01057194(tls_00bdd1b0_0.f_0, o, c * 12, 24); }
// as .fn_00fcdf68 00fcdf68
