// hkAlgorithm's recursive quicksort, inlined into itself. Its shape was read with the help of the public Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkBool_00e85e98 { char v; hkBool_00e85e98() {} hkBool_00e85e98(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct D_00e85e98 { u32 a, b; };
template <class T> static inline void sw(T* a, int i, int j) { T e = a[i]; a[i] = a[j]; a[j] = e; }
template <class T, class L> inline void quickSortRecursive(T* a, int d, int h, L less) { int i, j; T m __attribute__((aligned(16)));
do { i = h; j = d; { m = a[(d + h) >> 1];
  do { while (less(a[j], m)) j++; while (less(m, a[i])) i--; if (i >= j) { if (i != j) { sw(a, i, j); } i--; j++; } } while (j <= i); }
  if (d < i) quickSortRecursive(a, d, i, less); d = j; } while (j < h); }
template <class T, class L> static inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }
bool cmpf_00e85e98(const D_00e85e98& a, const D_00e85e98& b);
extern "C" void stub_00e85e98(D_00e85e98* a, int n) { quickSort(a, n, cmpf_00e85e98); }
// as ._Z18quickSortRecursiveI10D_00e85e98PFbRKS0_S2_EEvPT_iiT0_ 00e85e98
