#include "wkc2.h"
struct S { char p[36]; int k; }; struct G { void* o; }; extern "C" { extern G* g_006470f8_0; void* fn_002e4124(void*); bool fn_00321d04(void*); bool fn_00320a64(void*); bool fn_00321d54(void*); bool fn_00321df4(void*); } inline bool f1(void* x) { if (!fn_00321d04(x)) return false; if (fn_00320a64(x)) { if (fn_00321d54(x)) return true; } if (!fn_00321df4(x)) return false; return true; }
extern "C" {
extern "C" int fn_006470f8(S* s) { void* o = g_006470f8_0->o; if (!o) return 0; void* x = fn_002e4124(o); if (!x) return 0; bool b = f1(x); if (s->k == 9) return b; return 0; }
}
