#include "wkc2.h"

#include "wkc2_vmath.h"
#include "wkc2_ppu.h"
extern "C" { extern vf4 g_011fad00; float fn_00931da4(vf4* p, int n) { float r = 0; if (n > 2) { for (int i = 0; i < n; i++) { int j = (i + 1) % n; vf4 a = *(vf4*)(i * 16 + (u32)p), b = p[j]; r += vec_extract(vec_madd(vec_add(vec_splat(b, 2), vec_splat(a, 2)), vec_sub(vec_splat(b, 0), vec_splat(a, 0)), (vf4){-0.0f, -0.0f, -0.0f, -0.0f}), 0); } r = r * 0.5f; r = __builtin_fabsf(r); } return r; } }
