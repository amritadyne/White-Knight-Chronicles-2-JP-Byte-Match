#include "wkc2.h"
extern "C" struct T9 { u8 t[9]; } ; struct G { u64 p[2]; T9 t; }; extern "C" extern const G g_004271a8_0; extern "C" { int fn_004271a8(void*, u8 k) { T9 l = g_004271a8_0.t; for (u8 i = 0; l.t[i]; i++) if (l.t[i] == k) return (signed char)i; return -1; } } 
