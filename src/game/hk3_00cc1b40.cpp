// hkAlgorithm's recursive quicksort, inlined into itself. Its shape was read with the help of the public Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkBool_00cc1b40 { char v; hkBool_00cc1b40() {} hkBool_00cc1b40(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct C5_00cc1b40; typedef C5_00cc1b40* D_00cc1b40;
// The number of declarations decides which registers GCC gives the inlined copies.
extern int d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23;
extern int d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47;
extern int d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63, d64, d65, d66, d67, d68, d69, d70, d71;
extern int d72, d73, d74, d75, d76, d77, d78, d79, d80, d81, d82, d83, d84, d85, d86, d87, d88, d89, d90, d91, d92, d93, d94, d95;
extern int d96, d97, d98, d99, d100, d101, d102, d103, d104, d105;
template <class T> static inline void sw(T* a, int i, int j) { T* x = a + i; T* y = a + j; T e = *x; *x = *y; *y = e; }
template <class T, class L> inline void quickSortRecursive(T* a, int d, int h, L less) { int i, j; T m __attribute__((aligned(16))); do { j = d; i = h; m = a[(d + h) >> 1]; do { while (less(a[j], m)) j++; while (less(m, a[i])) i--; if (i >= j) { if (i != j) { sw(a, i, j); } i--; j++; }} while (i >= j); if (d < i) quickSortRecursive(a, d, i, less);  d = j; } while (d < h); }
template <class T, class L> static inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }
hkBool_00cc1b40 cmpf_00cc1b40(D_00cc1b40 a, D_00cc1b40 b);
extern "C" void stub_00cc1b40(D_00cc1b40* a, int n) { quickSort(a, n, cmpf_00cc1b40); }
// as ._Z18quickSortRecursiveIP11C5_00cc1b40PF15hkBool_00cc1b40S1_S1_EEvPT_iiT0_ 00cc1b40
