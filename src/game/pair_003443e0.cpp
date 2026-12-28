#include "wkc2.h"
typedef vector float vf; struct P { u32 z[2]; float x, y, z2; }; struct Q { char p[128]; void* h; }; struct BB { u32 z[2]; Q* q; }; struct GG { char p[108]; BB* r; }; extern "C" { extern GG* g_003443e0_0; u32 fn_0003f9e4(void*); P* fn_004a03a8(void*, u32, int); void fn_0003facc(void*, float); }
extern "C" {
#include "wkc2_ppu.h"
extern "C" static inline void sf(float* f, float x, float y, float z) { f[0] = x; f[1] = y; f[2] = z; } int fn_003443e0(char* a) { u32 k = fn_0003f9e4(a); a += 8; vf v = (vf){0,0,0,0}; P* p = fn_004a03a8(g_003443e0_0->r->q->h, k, 0); if (p) { vf u; sf((float*)&u, p->x, p->y, p->z2); v = u; } fn_0003facc(a, vec_extract(v, 0)); a += 8; fn_0003facc(a, vec_extract(v, 1)); a += 8; fn_0003facc(a, vec_extract(v, 2)); return 1; }
}
