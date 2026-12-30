#include "wkc2.h"
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; }  };
struct Eg; typedef Eg* T; typedef hkBool (*L)(T, T);
void xg(T* p, int d, int h, L const f) __asm__("xg");
static inline void l4(T* p, int d, int h, L f) { const int e = h; int i, j; do { i = e; j = d; { T s = p[(d + h) >> 1]; do { while (f(p[j], s)) j++; while (f(s, p[i])) i--; if (i >= j) { if (i != j) { T t = p[i]; p[i] = p[j]; p[j] = t; } i--; j++; } } while (j <= i); } if (d < i) xg(p, d, i, f); d = j; } while (e > j); }
static inline void l3(T* p, int d, int h, L f) { const int e = h; int i, j; do { i = e; j = d; { T s = p[(d + h) >> 1]; do { while (f(p[j], s)) j++; while (f(s, p[i])) i--; if (i >= j) { if (i != j) { T t = p[i]; p[i] = p[j]; p[j] = t; } i--; j++; } } while (j <= i); } if (d < i) l4(p, d, i, f); d = j; } while (e > j); }
static inline void l2(T* p, int d, int h, L f) { int e = h; int i, j; do { i = e; j = d; { T s = p[(d + h) >> 1]; do { while (f(p[j], s)) j++; while (f(s, p[i])) i--; if (i >= j) { if (i != j) { T t = p[i]; p[i] = p[j]; p[j] = t; } i--; j++; } } while (j <= i); } if (d < i) l3(p, d, i, f); __asm__("" : "+r"(j)); d = j; } while (e > j); }
static inline void l1(T* p, int d, int h, L f) { int i, j; do { i = h; j = d; { T s = p[(d + h) >> 1]; do { T* a; while (a = &p[j], f(*a, s)) j++; while (f(s, p[i])) i--; if (i >= j) { if (i != j) { T t = p[i]; p[i] = p[j]; p[j] = t; } i--; j++; } } while (j <= i); } if (d < i) { const long k = i; l2(p, d, k, f); } d = j; } while (h > j); }
void xg(T* p, int d, int h, L f) { int i, j; do { i = h; j = d; { T s = p[(d + h) >> 1]; do { while (f(p[j], s)) j++; while (f(s, p[i])) i--; if (i >= j) { if (i != j) { T t = p[i]; p[i] = p[j]; p[j] = t; } i--; j++; } } while (j <= i); } if (d < i) l1(p, d, i, f); d = j; } while (d < h); }
// as .xg 00e2e1e0
