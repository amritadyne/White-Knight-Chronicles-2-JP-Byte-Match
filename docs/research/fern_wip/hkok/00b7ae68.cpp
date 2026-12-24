extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { void* fn_01056994(u32); void* fn_00bc8580(void*, const void*, u32); int fn_00bce070(void*); int fn_00bce050(void*, u32*, u32*); int fn_0105af08(void*, u64); int fn_0105af28(void*); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
struct Mt { u32 x[6]; u64 id; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } inline u64 nx() { lk(); u64 r = id++; ul(); return r; } };
struct C { u32 z[118]; Mt m; };
struct Vb { virtual void v0(); };
struct Ob : Vb { void* w4; u32 w8, w12; void* w16; u64 id; inline Ob() : w8(0), w12(0), id(0) {} virtual void v0(); };
int f(C* c, Ob** out, const void* s, u32 n) { void* p = fn_01056994(n); fn_00bc8580(p, s, n); fn_00bce070(p); u32 a, b; fn_00bce050(p, &a, &b); Ob* o = new Ob; o->w8 = a; o->w4 = p; o->w16 = p; o->w12 = b; o->id = c->m.nx(); *out = o; return 0; }
// as ._Z1fP1CPP2ObPKvj 00b7ae68
