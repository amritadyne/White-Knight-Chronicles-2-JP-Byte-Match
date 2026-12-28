#include "wkc2.h"
struct U { union { u8 b; u16 h; u32 w; float f; }; u32 v; u8 k; u32 t; } __attribute__((aligned(16))); struct X { u32 z; }; struct M { char p[21216]; X x; }; struct S { char p[856012]; M* m; X* gx() { return m ? &m->x : 0; } }; struct G { char p[128]; S* s; }; extern "C" { extern G* g_001450e8_0; u32 fn_000f53a0(X*); bool fn_000fde80(S*, int, int, int, U*, int, int); }
extern "C" {
extern "C" bool fn_001450e8(u8 k, u32 v, void* p) { S* s = g_001450e8_0->s; X* x = s->gx(); U l = {{0}, 0, 0, 0}; switch (k) { case 0: l.b = *(u8*)p; break; case 1: l.b = *(u8*)p; break; case 2: l.h = *(u16*)p; break; case 3: l.w = *(u32*)p; break; case 4: l.f = *(float*)p; break; } l.k = k; l.v = v; l.t = fn_000f53a0(x); return fn_000fde80(s, 0, 4107, 16, &l, 1, 0); }
}
