#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct VC { vector float v; float& operator[](int i) { return ((float*)this)[i]; } void set(float a, float b, float c) { float* f = (float*)this; f[0] = a; f[1] = b; f[2] = c; } };
#include "wkc2_ppu.h"
struct F3 { float x, y, z; }; struct T3 { u16 i[3]; }; struct M4 { vector float r[4]; }; extern "C" { F3* fn_009394b4(void*, u32); T3* fn_00939410(void*, u32); float fn_00939554(void*, u32); }
static inline vector float mul(const M4& m, vector float v) { vector float z = ((vector float){0, 0, 0, 0}); vector float a = vec_madd(m.r[0], vec_splat(v, 0), z); vector float b = vec_madd(m.r[1], vec_splat(v, 1), z); a = vec_madd(m.r[2], vec_splat(v, 2), a); b = vec_madd(m.r[3], vec_splat(v, 3), b); return vec_add(a, b); }
extern "C" void fn_00933e88(void* s, const M4* m, u32 id, u8 t, VC* out) { F3* p = fn_009394b4(s, id); T3* q = fn_00939410(s, id) + t; float h = fn_00939554(s, id); VC c, b, a; F3* f = &p[q->i[0]]; F3* g = &p[q->i[1]]; F3* e = &p[q->i[2]]; a.set(f->x, h, f->z); a[3] = 1.0f; out[0].v = mul(*m, a.v); b.set(g->x, h, g->z); b[3] = 1.0f; out[1].v = mul(*m, b.v); c.set(e->x, h, e->z); c[3] = 1.0f; out[2].v = mul(*m, c.v); }