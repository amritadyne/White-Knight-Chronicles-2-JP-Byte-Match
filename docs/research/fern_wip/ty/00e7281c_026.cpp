// flags: -O3 -fno-strict-aliasing -fno-exceptions
// hkpConstraintConstructionKit. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } float& operator()(int i) { return ((float*)&v)[i]; } hkVector4(float x, float y, float z, float w) { set(x, y, z, w); } void set(float x, float y, float z, float w) { float* p = (float*)&v; p[0] = x; p[1] = y; p[2] = z; p[3] = w; } };
extern "C" { void fn_00c86620(void*, int); float fn_00c8cb90(float); float fn_00c8c8c8(float); void fn_00c8e19c(hkVector4*, const void*, const hkVector4&); }
template <class T> struct hkArray { T* d; int n; int cap; void pushBack(T t) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } int getSize() const { return n; } };
struct Scheme { int z; int size, solver, jacobian; void add(int s, int a, int b) { size += s; solver += a; jacobian += b; } hkArray<hkVector4> data; hkArray<int> commands; };
struct Kit { int z; Scheme* s; int numLinear; int numAngular; u8 lin[3]; u8 ang[3]; u8 f22, f23, f24, f25; };
struct Body { char z[240]; hkVector4 tr[4]; };
struct hkMatrix3 { hkVector4 c0, c1, c2; };
static inline int push(Kit* t, const hkVector4& q) { int i = t->s->data.getSize(); t->s->data.pushBack(q); return i; }
static inline int pushv(Kit* t, hkVector4 q) { int i = t->s->data.getSize(); t->s->data.pushBack(q); return i; }
static inline int cmd(Kit* t, int c, int a) { t->s->commands.pushBack(c); t->s->commands.pushBack(a); return 0; }
extern "C" int fn_00e7281c(Kit* t, u8 b, float f) { t->s->commands.pushBack(21); t->s->commands.pushBack(b); hkVector4 q(f, 0.0f, 0.0f, 0.0f); int i = t->s->data.getSize(); t->s->data.pushBack(q); t->s->add(64, 1, 2); return i; }
