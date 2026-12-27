#include "wkc2.h"
#include "wkc2.h"
struct P; struct E12 { u16 a, b; u32 z[2]; }; struct E20 { u32 z[5]; }; extern "C" { P* fn_005a5e48(void*, int); u32 fn_005afc18(P*); E12* fn_005b0260(P*); u32 fn_005afbf8(P*); E20* fn_005afe74(P*); }
extern "C" E20* fn_00556b60(void* s, u32 k) { P* p = fn_005a5e48(s, 0); if (fn_005afc18(p) > k) { E12* e = &fn_005b0260(p)[k]; if (fn_005afbf8(p) > e->b) return &fn_005afe74(p)[e->b]; } return 0; }
