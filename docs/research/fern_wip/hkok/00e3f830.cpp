extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct W;
extern "C" { void fn_00e3b900(W*, u32); void fn_00e3ae60(W*, u32); void fn_00e05df0(W*); void fn_00e05e24(W*); }
struct W { int z[34]; int a, b; int lk; int y; u8 q; int x; int k; void un() { lk--; if (lk == 0 && !q) { if (a) fn_00e05e24(this); if (k == 1 && b) fn_00e05df0(this); } } };
extern "C" u32 fn_00e3f830(W* w, u32 b, int c) { w->lk++; fn_00e3b900(w, b); if (c) fn_00e3ae60(w, b); w->un(); return b; }
// as .fn_00e3f830 00e3f830
