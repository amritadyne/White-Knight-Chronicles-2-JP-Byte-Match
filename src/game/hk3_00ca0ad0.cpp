extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
template <class T_00ca0ad0> struct Ar_00ca0ad0 { T_00ca0ad0* d; int n; int cap; T_00ca0ad0& operator[](int i) { return d[i]; } };
struct V_00ca0ad0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void wr(const void*, int); };
struct T_00ca0ad0 { int vt; int z; V_00ca0ad0* s; u8 sw; };
extern "C" void fn_00c86d2c(void*, const void*, int);
static inline void sw(char& a, char& b) { char t = a; a = b; b = t; }
// The generic writer follows hkOArchive::writeArrayGeneric as read from the public decompilation github.com/momusdigital/fnv_decomp (CC0).
static inline void sb(char& a, char& b) { char t = a; a = b; b = t; }
static inline void wg(T_00ca0ad0* t, const void* data, int es, int n) { if (!t->sw) { t->s->wr(data, es * n); return; } char b[512] __attribute__((aligned(16))); int tot = es * n; int rb = tot % 512; int rc = rb / es; int k = 512; int h = k / es; const char* cur = (const char*)data; while (tot > 0) { if (tot < 512) { h = rc; k = rb; } const int q = k; fn_00c86d2c(b, cur, q); switch (es) { case 2: { char* p = b; int i = 0; for (; i < h; i++) { sb(p[0], p[1]); p += 2; } } break; case 4: { char* p = b; int i = 0; for (; i < h; i++) { sb(p[0], p[3]); sb(p[1], p[2]); p += 4; } } break; case 8: { char* p = b; int i = 0; for (; i < h; i++) { sb(p[0], p[7]); sb(p[1], p[6]); sb(p[2], p[5]); sb(p[3], p[4]); p += 8; } } break; } t->s->wr(b, k); cur += k; tot -= k; } }
extern "C" void xg(T_00ca0ad0* t, unsigned long long v) { wg(t, &v, 8, 1); }
// as .xg 00ca0ad0
