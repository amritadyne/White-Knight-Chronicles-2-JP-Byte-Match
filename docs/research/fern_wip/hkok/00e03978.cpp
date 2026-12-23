extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T> struct Hk { T* d; int n; u32 cap; T& operator[](int i) { return d[i]; } void push(const T& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); T* p = d + n; n++; *p = x; } void push2(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n] = x; n++; } };
extern "C" void fn_00c86620(void*, int);
template<class T> struct H2 { T* d; int n; u32 cap; void push(const T& x) { if (n == (int)(cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); int k = n; d[k] = x; n = k + 1; } void push2(T x) { if (n == (int)(cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T* p = d + n; n++; *p = x; } void push3(T x) { if (n == (int)(cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); int k = n; d[k] = x; k++; n = k; } };
struct T;
struct E { void* p; };
struct Ev { T* t; E* e; int r; };
struct Ls { virtual void go(Ev*); };
struct T { int z[34]; Ar<Ls*> l; int y[47]; H2<E*> a; u8 c; };
extern "C" void fn_00e03978(T* t, E* e) { if (e->p) { Ev v; v.t = t; v.e = e; v.r = 0; Ar<Ls*>& l = t->l; for (int i = l.n - 1; i >= 0; i--) { if (l[i]) l[i]->go(&v); } if (v.r == 0) { t->a.push2(e); t->c = 1; } } }
// as .fn_00e03978 00e03978
