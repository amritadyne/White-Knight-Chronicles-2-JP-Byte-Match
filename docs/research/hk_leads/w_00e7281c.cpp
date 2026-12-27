// 00e7281c 00e729c8 00e7348c 00e73644: 84-88%: registers in the vector append (siblings: src/game/hkpConstraintConstructionKit.cpp).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } hkVector4(float x, float y, float z, float w) { union { float f[4]; vf4 q; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = w; v = u.q; } void set(float x, float y, float z, float w) { union { float f[4]; vf4 q; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = w; v = u.q; } };
extern "C" { void fn_00c86620(void*, int); float fn_00c8cb90(float); }
template <class T> struct hkArray { T* d; int n; int cap; void pushBack(const T& t) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } int pushI(vf4 v) { int i = n; T q; q.v = v; pushBack(q); return i; } int getSize() const { return n; } };
struct Scheme { int z; int size, solver, jacobian; void add(int s, int a, int b) { size += s; solver += a; jacobian += b; } hkArray<hkVector4> data; hkArray<int> commands; };
struct Kit { int z; Scheme* s; int numLinear; int numAngular; u8 lin[3]; u8 ang[3]; u8 f22, f23, f24, f25; };
union U { float f[4]; vf4 q; }; 
struct hkMatrix3 { hkVector4 c0, c1, c2; };
static inline int pushu(Kit* t, const U& u) { int i = t->s->data.getSize(); hkVector4 q; q.v = u.q; t->s->data.pushBack(q); return i; }
static inline int push(Kit* t, const hkVector4& q) { int i = t->s->data.getSize(); t->s->data.pushBack(q); return i; }
static inline int pushv(Kit* t, hkVector4 q) { int i = t->s->data.getSize(); t->s->data.pushBack(q); return i; }
static inline int cmd(Kit* t, int c, int a) { t->s->commands.pushBack(c); t->s->commands.pushBack(a); return 0; }
extern "C" {
int fn_00e7281c(Kit* t, u8 b, float f) { t->s->commands.pushBack(21); t->s->commands.pushBack(b); U u; u.f[0] = f; u.f[1] = 0.0f; u.f[2] = 0.0f; u.f[3] = 0.0f; int i = t->s->data.getSize(); hkVector4 q; q.v = u.q; t->s->data.pushBack(q); t->s->add(64, 1, 2); return i; }
int fn_00e729c8(Kit* t, u8 b, float f) { t->s->commands.pushBack(20); t->s->commands.pushBack(b); U u; u.f[0] = f; u.f[1] = 0.0f; u.f[2] = 0.0f; u.f[3] = 0.0f; int i = t->s->data.getSize(); hkVector4 q; q.v = u.q; t->s->data.pushBack(q); t->s->add(48, 1, 2); return i; }
int fn_00e7348c(Kit* t, u8 b, float f, float g) { t->s->commands.pushBack(17); t->s->commands.pushBack(b); U u; u.f[0] = f; u.f[1] = g; u.f[2] = 0.0f; u.f[3] = 0.0f; int i = t->s->data.getSize(); hkVector4 q; q.v = u.q; t->s->data.pushBack(q); t->s->add(48, 1, 1); return i; }
int fn_00e73644(Kit* t, u8 b, float f, float g) { t->s->commands.pushBack(16); t->s->commands.pushBack(b); U u; u.f[0] = f; u.f[1] = g; u.f[2] = 0.0f; u.f[3] = 0.0f; int i = t->s->data.getSize(); hkVector4 q; q.v = u.q; t->s->data.pushBack(q); t->s->add(64, 1, 1); return i; }
}
