extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct AI { int* d; int n; int cap; int& operator[](int i) { return d[i]; } int size() const { return n; } void rm(int i) { n--; for (int j = i; j < n; j++) d[j] = d[j + 1]; } void rm2(int i) { --n; for (int j = i; j < n; j++) { int* p = &d[j]; p[0] = p[1]; } } void rm3(int i) { n--; if (i >= n) return; do { d[i] = d[i + 1]; i++; } while (i < n); } };
extern "C" void fn_00f9daa8(int i, AI* t, int e) { t->rm(i); for (int j = i; j < e; j++) (*t)[j]--; }
// as .fn_00f9daa8 00f9daa8
