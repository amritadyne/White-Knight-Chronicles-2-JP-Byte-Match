extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" { __attribute__((noinline)) void stub_0105af08(int*, u32); __attribute__((noinline)) void stub_0105afa8(int*, int); __attribute__((noinline)) void stub_0105af28(int*); __attribute__((noinline)) void stub_0105b268(int*); __attribute__((noinline)) void stub_0105b1a8(int); }
struct Mx { int a[6]; void lk() { stub_0105af08(a, 0); } void un() { stub_0105af28(a); } };
struct T { int z[2]; Mx m; int c1[2]; int c2[2]; bool go, quit; int y; u64 arg; void (*f)(u64); };
extern "C" void fn_00b07488(u64 p) { T* t = (T*)(u32)p; for (;;) { t->m.lk(); while (!t->go) stub_0105afa8(t->c1, 0); t->m.un(); if (t->quit) break; t->f(t->arg); t->m.lk(); t->go = false; stub_0105b268(t->c2); t->m.un(); } stub_0105b1a8(0);  }
// as .fn_00b07488 00b07488
