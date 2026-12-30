#include "wkc2.h"
extern "C" void fn_00c86620(void*, int);
template<class T> struct Ar { T* d; int n; int c; T& operator[](int i) { return d[i]; } int sz() const { return n; } void pb(T const& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } };
struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual Ob* nx(int, Ob*); };
void xg(Ob* o, Ar<Ob*>& a) __asm__("xg");
void xg(Ob* o, Ar<Ob*>& a) { a.pb(o); for (Ob* c = o->nx(0, 0); c; c = o->nx(0, c)) xg(c, a); }
// as .xg 00d138d8
