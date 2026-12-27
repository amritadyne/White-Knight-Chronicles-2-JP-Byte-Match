extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
template <class T_00ca1600> struct Ar_00ca1600 { T_00ca1600* d; int n; int cap; T_00ca1600& operator[](int i) { return d[i]; } };
struct V_00ca1600 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void wr(const void*, int); };
struct T_00ca1600 { int vt; int z; V_00ca1600* s; u8 sw; };
extern "C" void fn_00c86d2c(void*, const void*, int);
extern "C" void fn_00ca1600(T_00ca1600* t, const char* p, int n) { if (t->sw) { int len = n * 4; int rem = len % 512; int hr = rem / 4; int k = 512, h = 128; char b[512] __attribute__((aligned(16))); const char* s = p; while (len > 0) { if (len < 512) { k = rem; h = hr; } fn_00c86d2c(b, s, k); char* q = b; char* r = b + 3; char* u = b + 1; char* v = b + 2; for (int i = 0; i < h; i++) { char x = *q; char y = *r; *q = y; *r = x; q = r + 1; r += 4; char c = *u; char d = *v; *u = d; *v = c; u += 4; v += 4; } t->s->wr(b, k); len -= k; s += k; } } else t->s->wr(p, n * 4); }
// as .fn_00ca1600 00ca1600
