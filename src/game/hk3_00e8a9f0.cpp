// hkAlgorithm's recursive quicksort, inlined into itself. Its shape was read with the help of the public Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkBool_00e8a9f0 { char v; hkBool_00e8a9f0() {} hkBool_00e8a9f0(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct D_00e8a9f0 { u16 k, v; };
struct O_00e8a9f0 { inline hkBool_00e8a9f0 operator()(const D_00e8a9f0& a, const D_00e8a9f0& b) { return a.k < b.k; } };
// The number of declarations decides which registers GCC gives the inlined copies.
extern int d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23;
extern int d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47;
extern int d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63, d64, d65, d66, d67, d68, d69, d70, d71;
extern int d72, d73, d74, d75, d76, d77, d78, d79, d80, d81;
template <class T, class L> void quickSortRecursive(T* a, int d, int h, L less) { int i, j;
do { i = h; j = d; { T m = a[(d + h) >> 1];
  do { while (less(a[j], m)) j++; while (less(m, a[i])) i--; if (i >= j) { if (i != j) { T& x = a[i]; T e = x; x = a[j]; a[j] = e; } i--; j++; } } while (j <= i); }
  if (d < i) quickSortRecursive(a, d, i, less); d = j; } while (j < h); }
template <class T, class L> static inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }
extern "C" void stub_00e8a9f0(D_00e8a9f0* a, int n) { quickSort(a, n, O_00e8a9f0()); }
// as ._Z18quickSortRecursiveI10D_00e8a9f010O_00e8a9f0EvPT_iiT0_ 00e8a9f0
