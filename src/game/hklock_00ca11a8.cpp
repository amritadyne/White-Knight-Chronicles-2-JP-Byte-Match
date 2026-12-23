extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
template <class T_00ca11a8> struct Ar_00ca11a8 { T_00ca11a8* d; int n; int cap; T_00ca11a8& operator[](int i) { return d[i]; } };
struct V_00ca11a8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void wr(const void*, int); };
struct T_00ca11a8 { int vt; int z; V_00ca11a8* s; u8 sw; };
extern "C" void fn_00c86d2c(void*, const void*, int);
static inline void sw(char& a, char& b) { char t = a; a = b; b = t; }
extern "C" void fn_00ca11a8(T_00ca11a8* t, const char* p, int n) { if (t->sw) { int len = n * 8; int rem = len % 512; int hr = rem / 8; int k = 512, h = 64; char b[512] __attribute__((aligned(16))); const char* s = p; while (len > 0) { if (len < 512) { k = rem; h = hr; } fn_00c86d2c(b, s, k); char* q = b; char* r = b + 7; char* a1 = b + 1; char* a6 = b + 6; char* a2 = b + 2; char* a5 = b + 5; char* a3 = b + 3; char* a4 = b + 4; for (int i = 0; i < h; i++) { sw(*q, *r); q = r + 1; r += 8; sw(*a1, *a6); a1 += 8; a6 += 8; sw(*a2, *a5); a2 += 8; a5 += 8; sw(*a3, *a4); a3 += 8; a4 += 8; } t->s->wr(b, k); len -= k; s += k; } } else t->s->wr(p, n * 8); }
// as .fn_00ca11a8 00ca11a8
