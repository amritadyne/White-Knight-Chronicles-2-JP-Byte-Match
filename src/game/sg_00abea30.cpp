#include "wkc2.h"
struct Fl_00abea30 { virtual const char* v0(); virtual const char* v4(); virtual const char* v8(); virtual const char* v12(u32); }; struct Ps_00abea30 { char z[64]; Fl_00abea30* m_64; char y[252]; u32 m_320; };
const char* f_00abea30(Ps_00abea30* p, u32 k) { switch (k - p->m_320) { case 0: return "PSARC_DECOMPRESS1_64K"; case 1: return "PSARC_DECOMPRESS2_64K"; case 2: return "PSARC_DECOMPRESS3_64K"; case 3: return "PSARC_DECOMPRESS4_64K"; } return p->m_64->v12(k); }
// as ._Z10f_00abea30P11Ps_00abea30j 00abea30
