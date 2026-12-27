typedef vector float vf4;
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
int fn_00e71f80(Kit* t, const hkVector4& v, int k) { t->s->commands.pushBack(5); t->s->commands.pushBack(k); int i = t->s->data.getSize(); t->s->data.pushBack(v); u8& a = t->ang[k]; u8& b = t->lin[k]; b = 1; a = 1; return i; }
}
// as .fn_00e71f80 00e71f80
