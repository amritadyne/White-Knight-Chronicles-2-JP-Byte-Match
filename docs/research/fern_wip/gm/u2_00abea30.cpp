#include "wkc2.h"
struct Fl { virtual const char* v0(); virtual const char* v4(); virtual const char* v8(); virtual const char* v12(u32); }; struct Ps { char z[64]; Fl* m_64; char y[252]; u32 m_320; };
const char* f(Ps* p, u32 k) { switch (k - p->m_320) { case 0: return "PSARC_DECOMPRESS1_64K"; case 1: return "PSARC_DECOMPRESS2_64K"; case 2: return "PSARC_DECOMPRESS3_64K"; case 3: return "PSARC_DECOMPRESS4_64K"; } return p->m_64->v12(k); }
// as ._Z1fP2Psj 00abea30
