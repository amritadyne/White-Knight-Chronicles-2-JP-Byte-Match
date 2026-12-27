#include "wkc2.h"
struct Gr; struct Vw { void* a; void* b; void* c; }; extern "C" { u8 fn_00ae4d4c(Gr*, u16*, u16*, u16*); u8 fn_00ae3b08(Gr*, u32*, u16, u16); void fn_00ae4e2c(Gr*, u16); u8 fn_00ae4ec4(Gr*, u32*, int, u16, u16); void fn_00b20fdc(void*, u32, u32, u16, u32); }
void f(void* p, Gr* g, Vw* n) { u32* y = (u32*)&n->b; u32* z = (u32*)&n->c; void* o = n->a; u16 t, k, l; u32 v; while (fn_00ae4d4c(g, &t, &k, &l)) { switch (t) { case 4: case 7: case 8: case 9: case 11: if (fn_00ae4ec4(g, &v, 1, k, l)) fn_00b20fdc(o, *y, *z, t, v); case 5: case 6: case 10: case 12: if (fn_00ae3b08(g, &v, k, l)) fn_00b20fdc(o, *y, *z, t, v); break; default: fn_00ae4e2c(g, l); break; } } }
// as ._Z1fPvP2GrP2Vw 00b13c18
