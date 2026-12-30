#include "wkc2.h"
extern "C" { void fn_00c86620(void*, int); void fn_00c86d2c(void*, const void*, int); }
struct hkBool { char v; hkBool(bool b) : v(b) {} };
template<class T> struct Ar { T* d; int n; int c; int cp() const { return c & 0x3fffffff; } T* eb(int k) { const int o = n; n += k; return d + o; } T& ex() { if (n == cp()) fn_00c86620(this, sizeof(T)); T& r = d[n]; n++; return r; } void pb(const T& t) { if (n == cp()) fn_00c86620(this, sizeof(T)); d[n++] = t; } };
struct S36 { u32 a[9]; };
struct Q { u32 a, b, c, d, e, f; int ty; int s, t; };
struct A { Ar<Ar<Q> > v; Ar<char> b; hkBool ad(const char* s, const char* e, const Q& q) __asm__("xg"); };
hkBool A::ad(const char* s, const char* e, const Q& q) { const int n = e - s; Ar<char>& w = b; if (w.cp() - w.n < n) return false;
  Q& r = v.d[q.ty].ex(); r = q; { const int o = w.n; r.s = o; r.t = o + n; } { char* p = w.eb(n); fn_00c86d2c(p, s, n); } return true; }
// as .xg 00cc3f28
