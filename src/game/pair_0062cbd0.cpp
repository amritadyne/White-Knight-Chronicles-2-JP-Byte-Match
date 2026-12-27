#include "wkc2.h"
extern "C" union T8 { u64 q; u8 a[8]; }; struct G { char p[128]; T8 t; }; extern G g_0062cbd0_0; extern "C" u8 fn_0062cbd0(void*, int i) { T8 t = g_0062cbd0_0.t; return t.a[i]; }
