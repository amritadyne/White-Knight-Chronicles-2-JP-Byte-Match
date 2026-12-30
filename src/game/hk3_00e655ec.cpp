#include "wkc2.h"
extern "C" { void* fn_00bc8580(void*, const void*, int); void stub_01056d34(const void*, const void*, int, void*); void stub_01056d44(const void*, int, const void*, void*); }
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct At { u16 ty; hkBool ig() const { return ty == 22; } };
static inline int is(const At* a) { return a->ty == 22; }
static inline hkBool ib(const At* a) { return a->ty == 22; }
struct Inf { int a[4]; At* at; int sz; };
struct Cd { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void gi(Inf&) const; };
struct In { char z[128]; float f; char y[220]; } __attribute__((aligned(16)));
struct X { void* vt; u32 a, b; Cd* c; u32 z[3]; float f; void xg(const In& i, void* o) __asm__("xg"); };
void X::xg(const In& i, void* o) { In n = i; n.f *= f; Inf q; c->gi(q); const At* a = q.at; const int s = q.sz; if (is(a)) stub_01056d34(a, &n, 1, o); else stub_01056d44(a, s, &n, o); }
// as .xg 00e655ec
