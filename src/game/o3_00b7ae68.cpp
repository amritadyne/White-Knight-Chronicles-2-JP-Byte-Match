extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { void* fn_01056994(u32); void* fn_00bc8580(void*, const void*, u32); int fn_00bce070(void*); int fn_00bce050(void*, u32*, u32*); int fn_0105af08(void*, u64); int fn_0105af28(void*); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
struct Mt_00b7ae68 { u32 x[6]; u64 id; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } inline u64 nx() { lk(); u64 r = id++; ul(); return r; } };
struct C_00b7ae68 { u32 z[118]; Mt_00b7ae68 m; };
struct Vb_00b7ae68 { virtual void v0(); };
struct Ob_00b7ae68 : Vb_00b7ae68 { void* w4; u32 w8, w12; void* w16; u64 id; inline Ob_00b7ae68() : w8(0), w12(0), id(0) {} virtual void v0(); };
int f_00b7ae68(C_00b7ae68* c, Ob_00b7ae68** out, const void* s, u32 n) { void* p = fn_01056994(n); fn_00bc8580(p, s, n); fn_00bce070(p); u32 a, b; fn_00bce050(p, &a, &b); Ob_00b7ae68* o = new Ob_00b7ae68; o->w8 = a; o->w4 = p; o->w16 = p; o->w12 = b; o->id = c->m.nx(); *out = o; return 0; }
// as ._Z10f_00b7ae68P10C_00b7ae68PP11Ob_00b7ae68PKvj 00b7ae68
