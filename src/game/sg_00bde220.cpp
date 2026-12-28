// Pool with a counted object and two parallel arrays: frees everything.
#include "wkc2.h"
struct K { void* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };
extern "C" void fn_0002b8ec(K, void*, u32);
struct Rec { char c[112]; };
struct Ob { u32 a, b; int n; };
extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); void fn_00bc3c70(void*, void*); void fn_00bdcd68(void*, K, void*); }
struct Lk { Lk() { fn_00bc3a20(fn_00096b70()); } ~Lk() { fn_00bc3a40(fn_00096b70()); } };
struct Pb { u32 v; u32 ff; u32 cnt; int tag; Rec* r; u32 w; void fp(void*& p, u32 z) { fn_0002b8ec(K(tag), p, cnt * z & ~15); } void go0() { if (r) { fn_0002b8ec(K(tag), r, (cnt * 112) & ~15); r = 0; } ff = 0; cnt = 0; tag = -1; w = 0; } };
struct P : Pb { Ob* ob; void *a, *b; u32 w1; void ar() { if (ob) { fn_00bc3a20(fn_00096b70()); if (ob->n) fn_00bc3c70(fn_00096b70(), ob); fn_00bc3a40(fn_00096b70()); fn_00bdcd68(ob, K(10), ob); ob = 0; } if (a) { fp(a, 48); a = 0; } if (b) { fp(b, 48); b = 0; } ob = 0; w1 = 0; } void go() { ar(); go0(); } };
extern "C" void fn_00bde220(P* p) { p->go(); }
