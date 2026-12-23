extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
typedef __vector float vf;
extern "C" { void fn_00c86620(void*, int); int fn_00c91ca4(void*); }
template <class T> struct Hk { T* d; int n; int cap; void push(const T& x) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = x; } };
template <> inline void Hk<vf>::push(const vf& x) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, 16); int k = n; n = k + 1; d[k] = x; }
struct Cb { int a, vb, nc, ni; Hk<vf> v; Hk<int> i; int p[3]; Hk<void*> o; };
struct T { int a; Cb* c; };
static inline vf mk(float x, float y, float z, float w) { union { float f[4]; vf v; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = w; return u.v; }
extern "C" int fn_00e72de8(T* t, u8 k, void* o) { t->c->i.push(14); t->c->i.push(k); int r = t->c->v.n; union { float f[4]; vf v; } u; u.f[0] = (float)t->c->o.n; u.f[1] = 0; u.f[2] = 0; u.f[3] = 0; vf q = u.v; fn_00c91ca4(o); t->c->v.push(q); t->c->o.push(o); Cb* c = t->c; c->vb += 64; c->nc += 1; c->ni += 3; return r; }
// as .fn_00e72de8 00e72de8
