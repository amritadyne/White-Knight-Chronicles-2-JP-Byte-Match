// hkAlgorithm's recursive quicksort, inlined into itself. Its shape was read with the help of the public Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkBool_00e00a60 { char v; hkBool_00e00a60() {} hkBool_00e00a60(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct hkpCollidable { u32 z[5]; u32 k; };
typedef hkpCollidable* D_00e00a60;
struct Order { inline hkBool_00e00a60 operator()(D_00e00a60 a, D_00e00a60 b) { return a->k < b->k; } };

template <class T> static inline void sw(T& a, T& b) { T e = a; a = b; b = e; }
template <class T, class L> inline void quickSortRecursive(T* a, int d, int h, L less) { T m __attribute__((aligned(16))); int i; int j; begin: j = d; i = h; m = a[(d + h) >> 1]; do { while (less(a[j], m)) ++j; while (less(m, a[i])) --i; if (i >= j) { if (i != j) { sw(a[i], a[j]); } --i; ++j; }} while (i >= j); if (d < i) quickSortRecursive(a, d, i, less); if (j < h) { d = j; goto begin; } }
template <class T, class L> static inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }
template <class T, class L> static inline void quickSort1(T* a, int n, L less) { quickSort(a, n, less); }
template <class T, class L> static inline void quickSort2(T* a, int n, L less) { quickSort1(a, n, less); }
template <class T, class L> static inline void quickSort3(T* a, int n, L less) { quickSort2(a, n, less); }

extern "C" void stub_00e00a60(D_00e00a60* a, int n) { quickSort3(a, n, Order()); }

