#include "wkc2.h"
struct C1 { char p[256]; void* o; }; struct B { u32 z[2]; C1* c; }; struct G { char p[108]; B* b; }; extern "C" { extern G* g_0080dee4_0; void fn_0041e490(void*, u8); }
extern "C" {
extern "C" void fn_0080dee4(void*, signed char k) { int i = k; if (i < 0) k = 0; else if (i > 2) k = 2; u8 u = k; B* b = g_0080dee4_0->b; if (!b) return; C1* c = b->c; if (!c) return; if (!c->o) return; fn_0041e490(c->o, u); }
}
