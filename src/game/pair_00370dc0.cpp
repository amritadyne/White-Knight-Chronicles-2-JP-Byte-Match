#include "wkc2.h"
struct Q2 { char p[256]; u32 h; }; struct Q1 { u32 z[2]; Q2* q; }; struct G { char p[108]; Q1* q; }; extern "C" { extern G* g_00370dc0_0; u8 fn_0041da3c(u32); u32 fn_00073a50(); u32 fn_00073970(); u32 fn_000739a8(); }
extern "C" {
extern "C" u32 fn_00370dc0() { switch (fn_0041da3c(g_00370dc0_0->q->q->h)) { case 0: return fn_00073a50(); case 1: return fn_000739a8(); case 2: return fn_00073970(); } return fn_00073a50(); }
}
