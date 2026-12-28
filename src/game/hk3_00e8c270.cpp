// hkAlgorithm's recursive quicksort, inlined into itself. Its shape was read with the help of the public Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkBool_00e8c270 { char v; hkBool_00e8c270() {} hkBool_00e8c270(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct D_00e8c270 { u16 k; u16 v; };
struct O_00e8c270 { inline hkBool_00e8c270 operator()(const D_00e8c270& a, const D_00e8c270& b) { return a.k < b.k || (a.k == b.k && a.v < b.v); } };
// The number of declarations decides which registers GCC gives the inlined copies.
extern int d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23;
extern int d24, d25;
template <class T, class L> void quickSortRecursive(T* a, int d, int h, L less) { int i, j;
do { i = h; j = d; { T m = a[(d + h) >> 1];
  do { while (less(a[j], m)) j++; while (less(m, a[i])) i--; if (i >= j) { if (i != j) { T& x = a[i]; T e = x; x = a[j]; a[j] = e; } i--; j++; } } while (j <= i); }
  if (d < i) quickSortRecursive(a, d, i, less); d = j; } while (j < h); }
template <class T, class L> static inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }
extern "C" void stub_00e8c270(D_00e8c270* a, int n) { quickSort(a, n, O_00e8c270()); }
// as ._Z18quickSortRecursiveI10D_00e8c27010O_00e8c270EvPT_iiT0_ 00e8c270
