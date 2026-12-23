extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void go(const void*, int); };
struct T { int z[2]; S* s; u8 f; };
extern "C" void fn_00c86d2c(void*, const void*, int);
extern "C" void fn_00ca17d8(T* t, const char* p, int n) { if (t->f) { int len = n * 2; int rem = len % 512; int hr = rem / 2; int k = 512, h = 256; char b[512]; const char* s = p; while (len > 0) { if (len < 512) { k = rem; h = hr; } fn_00c86d2c(b, s, k); char* q = b; char* r = b + 1; for (int i = 0; i < h; i++) { char x = *q; char y = *r; *q = y; *r = x; q = r + 1; r += 2; } t->s->go(b, k); len -= k; s += k; } } else t->s->go(p, n * 2); }
// as .fn_00ca17d8 00ca17d8
