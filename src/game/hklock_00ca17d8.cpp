extern "C" void stub_any();
#include "wkc2.h"
template <class T_00ca17d8> struct Ar_00ca17d8 { T_00ca17d8* d; int n; int cap; T_00ca17d8& operator[](int i) { return d[i]; } };
struct S_00ca17d8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void go(const void*, int); };
struct T_00ca17d8 { int z[2]; S_00ca17d8* s; u8 f; };
extern "C" void fn_00c86d2c(void*, const void*, int);
extern "C" void fn_00ca17d8(T_00ca17d8* t, const char* p, int n) { if (t->f) { int len = n * 2; int rem = len % 512; int hr = rem / 2; int k = 512, h = 256; char b[512]; const char* s = p; while (len > 0) { if (len < 512) { k = rem; h = hr; } fn_00c86d2c(b, s, k); char* q = b; char* r = b + 1; for (int i = 0; i < h; i++) { char x = *q; char y = *r; *q = y; *r = x; q = r + 1; r += 2; } t->s->go(b, k); len -= k; s += k; } } else t->s->go(p, n * 2); }
// as .fn_00ca17d8 00ca17d8
