#include "wkc2.h"
typedef vector float vf; struct D { char p[336]; union { float f[4]; u64 u[2]; }; char q[880]; vf v; u32 k; }; extern "C" static D** __attribute__((noinline)) stub_00980458(void* p0, int p1, vf p2) { D** r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
#include "wkc2_ppu.h"
int fn_00981128(void* s, int a, vf v) { D** e = stub_00980458(s, a, v); if (!e) return 0; D* d = *e; if (!d) return 0; if (d->k != 0) { d->v = v; return 1; } union F { struct { float a, b, c, d; }; u64 q[2]; } f; f.a = vec_extract(v, 0); f.b = vec_extract(v, 1); f.c = vec_extract(v, 2); f.d = vec_extract(v, 3); *(F*)d->f = f; return 1; }
}
