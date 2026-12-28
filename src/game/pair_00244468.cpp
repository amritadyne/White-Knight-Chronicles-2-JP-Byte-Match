#include "wkc2.h"
extern "C" { void fn_00bc2ea0(void*); void fn_00bc2eb0(void*); void fn_00bc2ec0(void*); int fn_00bc2ed0(void*); void fn_00077ac8(void*, void*, int, int); void fn_00077bec(void*, void*, int, int); void fn_00032810(void*); void fn_00032978(void*); int fn_000769b4(void*, const char*, int, int, int, int); } struct G { float z, a, b, c; float q[14]; float d; float r[4]; u8 x, y; u32 k, k2; }; extern "C" { G g_014dcb38; extern char g_011aff30[]; } 
extern "C" void fn_00244468(int a, int b) { if (!(a != 1)) { if (b != 65535) return; fn_00bc2ea0(&g_014dcb38.x); fn_00bc2eb0(&g_014dcb38.y); g_014dcb38.a = 0.130899698f;
g_014dcb38.b = 0.17453292f;
g_014dcb38.d = 0.17453292f;
g_014dcb38.c = 0.52359879f;
 g_014dcb38.k = fn_000769b4(g_011aff30, "CUSTOM_EFFECT_IN", 0, -1, 0, 0); g_014dcb38.k2 = fn_000769b4(g_011aff30, "CUSTOM_EFFECT_OUT", 0, -1, 0, 0); return; } else { if (a == 0) { if (b != 65535) return; fn_00bc2ec0(&g_014dcb38.y); fn_00bc2ed0(&g_014dcb38.x); return; } return; } }
