extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct T { int z; void* q; int y[6]; int m0[8]; int m[6]; int c1[2]; int c2[2]; bool go, quit; };
extern "C" { __attribute__((noinline)) void stub_0105af08(int*, u32); __attribute__((noinline)) void stub_0105afa8(int*, int); __attribute__((noinline)) void stub_0105af28(int*); __attribute__((noinline)) void stub_0105b268(int*); __attribute__((noinline)) void stub_0105b1a8(int); void fn_00aff508(void*); }
extern "C" void fn_00b07cb4(u64 p) { T* t = (T*)(u32)p; for (;;) { stub_0105af08(t->m, 0); while (!t->go) stub_0105afa8(t->c1, 0); stub_0105af28(t->m); if (t->quit) break; stub_0105af08(t->m0, 0); fn_00aff508(t->q); stub_0105af28(t->m0); stub_0105af08(t->m, 0); t->go = false; stub_0105b268(t->c2); stub_0105af28(t->m); } stub_0105b1a8(0); }
// as .fn_00b07cb4 00b07cb4
