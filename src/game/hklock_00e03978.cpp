extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e03978> struct Ar_00e03978 { T_00e03978* d; int n; int cap; T_00e03978& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T_00e03978> struct Hk_00e03978 { T_00e03978* d; int n; u32 cap; T_00e03978& operator[](int i) { return d[i]; } void push(const T_00e03978& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00e03978)); T_00e03978* p = d + n; n++; *p = x; } void push2(T_00e03978 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00e03978)); d[n] = x; n++; } };
extern "C" void fn_00c86620(void*, int);
template<class T_00e03978> struct H2_00e03978 { T_00e03978* d; int n; u32 cap; void push(const T_00e03978& x) { if (n == (int)(cap & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e03978)); int k = n; d[k] = x; n = k + 1; } void push2(T_00e03978 x) { if (n == (int)(cap & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e03978)); T_00e03978* p = d + n; n++; *p = x; } void push3(T_00e03978 x) { if (n == (int)(cap & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e03978)); int k = n; d[k] = x; k++; n = k; } };
struct T_00e03978;
struct E_00e03978 { void* p; };
struct Ev_00e03978 { T_00e03978* t; E_00e03978* e; int r; };
struct Ls_00e03978 { virtual void go(Ev_00e03978*); };
struct T_00e03978 { int z[34]; Ar_00e03978<Ls_00e03978*> l; int y[47]; H2_00e03978<E_00e03978*> a; u8 c; };
extern "C" void fn_00e03978(T_00e03978* t, E_00e03978* e) { if (e->p) { Ev_00e03978 v; v.t = t; v.e = e; v.r = 0; Ar_00e03978<Ls_00e03978*>& l = t->l; for (int i = l.n - 1; i >= 0; i--) { if (l[i]) l[i]->go(&v); } if (v.r == 0) { t->a.push2(e); t->c = 1; } } }
// as .fn_00e03978 00e03978
