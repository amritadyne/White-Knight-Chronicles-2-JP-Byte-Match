#include "wkc2.h"
struct M { u16 a, b, c; void z() { a = 0; b = 0; c = 0;} void z2(u16 x, u16 y, u16 w) { c = w; a = x; b = y;} }; static inline M* id(M* m) { return m; } struct N { M x, y; u32 k; u32 l; u8 e, f; u16 h; void z() { e = 14; f = 1; k = 0; l = 0; h = 0;y.z(); id(&x)->z(); } }; 
extern "C" {
extern "C" void fn_00272024(u32 n) { ((N*)n)->z(); }
}
