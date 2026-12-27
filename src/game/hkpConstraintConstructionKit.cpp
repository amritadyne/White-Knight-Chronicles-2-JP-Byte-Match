// hkpConstraintConstructionKit. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } hkVector4(float x, float y, float z, float w) { union { float f[4]; vf4 q; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = w; v = u.q; } void set(float x, float y, float z, float w) { union { float f[4]; vf4 q; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = w; v = u.q; } };
extern "C" { void fn_00c86620(void*, int); float fn_00c8cb90(float); float fn_00c8c8c8(float); void fn_00c8e19c(hkVector4*, const void*, const hkVector4&); }
template <class T> struct hkArray { T* d; int n; int cap; void pushBack(const T& t) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } int getSize() const { return n; } };
struct Scheme { int z; int size, solver, jacobian; void add(int s, int a, int b) { size += s; solver += a; jacobian += b; } hkArray<hkVector4> data; hkArray<int> commands; };
struct Kit { int z; Scheme* s; int numLinear; int numAngular; u8 lin[3]; u8 ang[3]; u8 f22, f23, f24, f25; };
struct Body { char z[240]; hkVector4 tr[4]; };
struct hkMatrix3 { hkVector4 c0, c1, c2; };
static inline int push(Kit* t, const hkVector4& q) { int i = t->s->data.getSize(); t->s->data.pushBack(q); return i; }
static inline int pushv(Kit* t, hkVector4 q) { int i = t->s->data.getSize(); t->s->data.pushBack(q); return i; }
static inline int cmd(Kit* t, int c, int a) { t->s->commands.pushBack(c); t->s->commands.pushBack(a); return 0; }
static inline int setA(Kit* t, const hkVector4& v) { t->s->commands.pushBack(1); int i = t->s->data.getSize(); t->s->data.pushBack(v); t->f24 = 1; return i; }
static inline int setB(Kit* t, const hkVector4& v) { t->s->commands.pushBack(2); int i = t->s->data.getSize(); t->s->data.pushBack(v); t->f25 = 1; return i; }
static inline void setB2(Kit* t, const hkVector4& v) { t->s->commands.pushBack(2); t->s->data.pushBack(v); }
extern "C" {
int fn_00e719d8(Kit* t, const hkMatrix3& m) { t->s->commands.pushBack(9); int i = t->s->data.getSize(); t->s->data.pushBack(m.c0); t->s->data.pushBack(m.c1); t->s->data.pushBack(m.c2); t->f23 = 1; return i; }
int fn_00e71ba4(Kit* t, const hkMatrix3& m) { t->s->commands.pushBack(8); int i = t->s->data.getSize(); t->s->data.pushBack(m.c0); t->s->data.pushBack(m.c1); t->s->data.pushBack(m.c2); t->f22 = 1; return i; }
void fn_00e71d70(Kit* t) { t->s->commands.pushBack(7); t->s->add(48, 1, 1); t->s->add(48, 1, 1); t->s->add(48, 1, 1);  }
void fn_00e71e70(Kit* t, int k) { t->s->commands.pushBack(6); t->s->commands.pushBack(k); t->s->add(48, 1, 1);  }
int fn_00e72108(Kit* t, const hkVector4& v, int k) { t->s->commands.pushBack(4); t->s->commands.pushBack(k); int i = t->s->data.getSize(); t->s->data.pushBack(v); t->ang[k] = 1; return i; }
int fn_00e7228c(Kit* t, const hkVector4& v, int k) { t->s->commands.pushBack(3); t->s->commands.pushBack(k); int i = t->s->data.getSize(); t->s->data.pushBack(v); t->lin[k] = 1; return i; }
int fn_00e726f0(Kit* t, float f) { t->numLinear++; t->s->commands.pushBack(22); hkVector4 q(f, 0.0f, 0.0f, 0.0f); int i = t->s->data.getSize(); t->s->data.pushBack(q); return i; }
int fn_00e73058(Kit* t, u8 b, u8 c, float f, float g) { t->s->commands.pushBack(19); t->s->commands.pushBack(b); t->s->commands.pushBack(c); float x = fn_00c8c8c8(f); float y = fn_00c8c8c8(g); hkVector4 q(x, y, 0.0f, 0.0f); int i = t->s->data.getSize(); t->s->data.pushBack(q); t->s->add(48, 1, 1); return i; }
int fn_00e732d0(Kit* t, u8 b, float f) { t->s->commands.pushBack(18); t->s->commands.pushBack(b); float g = fn_00c8cb90(f); hkVector4 q(g, 100.0f, 0.0f, 0.0f); int i = t->s->data.getSize(); t->s->data.pushBack(q); t->s->add(48, 1, 1); return i; }
int fn_00e737fc(Kit* t, const hkVector4& v) { t->s->commands.pushBack(2); int i = t->s->data.getSize(); t->s->data.pushBack(v); t->f25 = 1; return i; }
int fn_00e73904(Kit* t, const hkVector4& v) { t->s->commands.pushBack(1); int i = t->s->data.getSize(); t->s->data.pushBack(v); t->f24 = 1; return i; }
void fn_00e73a10(Kit* t) { t->s->commands.pushBack(13); t->s->add(48, 1, 1); t->s->add(48, 1, 1); t->s->add(48, 1, 1);  }
void fn_00e73b10(Kit* t, int k) { t->s->commands.pushBack(12); t->s->commands.pushBack(k); t->s->add(48, 1, 1); t->s->add(48, 1, 1);  }
int fn_00e73d14(Kit* t, const Body* a, const Body* b, const hkVector4& p) { hkVector4 pa; fn_00c8e19c(&pa, a->tr, p); hkVector4 pb; fn_00c8e19c(&pb, b->tr, p); int i = setA(t, pa); setB2(t, pb); t->f24 = 1; t->f25 = 1; return i; }
}
