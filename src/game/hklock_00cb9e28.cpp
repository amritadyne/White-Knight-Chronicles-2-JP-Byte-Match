extern "C" void stub_any();
#include "wkc2_lock.h"
struct R_00cb9e28 { u32 a; s16 n; u16 k; };
extern HkLock* G;
extern "C" void fn_00cb9e28(R_00cb9e28* r, int m) { switch (r->a) { case (u32)-47: return; case (u32)-63: case (u32)-31: case (u32)-15: G->lock(); r->a = m == 1 ? -31 : -63; break; default: G->lock(); break; } r->k <<= 1; r->n++; G->unlock(); }
// as .fn_00cb9e28 00cb9e28
