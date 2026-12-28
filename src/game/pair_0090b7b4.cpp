#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct O { char p[10220]; bool b; }; struct X { u32 z; void* v; }; struct X2 { u32 z, b, z2, c; }; struct G { char p[120]; void* snd; }; struct S { char p[36]; O* o; char q[96]; u32 f; };
extern "C" { extern G* g_014a54b8; extern u32 g_0141f098, g_0141f09c, g_0141f0a0, g_0141f100; int fn_00bc80c0(void*, u32); int fn_00bc80e0(D*, void*, int); int fn_008f5634(O*); u8 fn_008f7398(O*); int fn_008f6624(O*); int fn_008fa9b8(O*); int fn_008fa8fc(O*, int); int fn_008fb748(O*); u8 fn_008f7514(O*); u8 fn_008f75f4(O*); }
extern "C" int fn_0090b7b4(S* s, void*, D1* d, X* y, X2* x) { void* n = g_014a54b8->snd;
if (x->b & 1) return 1; if (x->b & 2) { if (fn_008f5634(s->o) != -1 && fn_008f7398(s->o)) { fn_008fb748(s->o); return 1; } if (fn_008f5634(s->o) != -1 && !fn_008f7398(s->o)) { fn_00bc80c0(n, g_0141f09c); fn_008f6624(s->o); } return 1; }
if (x->b & 4) { fn_00bc80c0(n, g_0141f0a0); s->f |= 1; fn_00bc80e0(d, y->v, 4); return 1; }
if (x->c & 16) { fn_00bc80c0(n, g_0141f098); s->f |= 32; fn_00bc80e0(d, y->v, 4); return 1; }
if (x->c & 0x400) { fn_00bc80c0(n, g_0141f100); s->f |= 2; fn_00bc80e0(d, y->v, 4); fn_008fa9b8(s->o); fn_008fa8fc(s->o, 1); return 1; }
if (x->c & 0x80) { fn_00bc80c0(n, g_0141f100); s->f |= 4; fn_00bc80e0(d, y->v, 4); fn_008fa9b8(s->o); fn_008fa8fc(s->o, 0); return 1; }
if (x->c & 2) { if (fn_008f7514(s->o) && !fn_008f75f4(s->o)) { s->f |= 8; fn_00bc80e0(d, y->v, 4); s->o->b = 1; } return 1; }
if (x->c & 32) { fn_00bc80c0(n, g_0141f098); s->f |= 16; fn_00bc80e0(d, y->v, 4); return 1; } return 1; }
