extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e3f830> struct Ar_00e3f830 { T_00e3f830* d; int n; int cap; T_00e3f830& operator[](int i) { return d[i]; } };
struct W_00e3f830;
extern "C" { void fn_00e3b900(W_00e3f830*, u32); void fn_00e3ae60(W_00e3f830*, u32); void fn_00e05df0(W_00e3f830*); void fn_00e05e24(W_00e3f830*); }
struct W_00e3f830 { int z[34]; int a, b; int lk; int y; u8 q; int x; int k; void un() { lk--; if (lk == 0 && !q) { if (a) fn_00e05e24(this); if (k == 1 && b) fn_00e05df0(this); } } };
extern "C" u32 fn_00e3f830(W_00e3f830* w, u32 b, int c) { w->lk++; fn_00e3b900(w, b); if (c) fn_00e3ae60(w, b); w->un(); return b; }
// as .fn_00e3f830 00e3f830
