#include "wkc2.h"

#include "wkc2_vmath.h"
#include "wkc2_ppu.h"
extern "C" static inline vf4 dt(vf4 a, vf4 b) { vf4 r = vec_madd(a, b, VF4(0.0f)); r = vec_madd(vec_sld(a, a, 4), vec_sld(b, b, 4), r); return vec_madd(vec_sld(a, a, 8), vec_sld(b, b, 8), r); } static inline vf4 sq(vf4 x) { vf4 zero = VF4(0.0f), half = VF4(0.5f), one = VF4(1.0f); vf4 y0 = vec_rsqrte(x); vu4 cmp = vec_or((vu4)vec_cmpeq(x, zero), (vu4)vec_cmpeq(y0, zero)); vf4 y0x = vec_madd(y0, x, zero); vf4 y0xh = vec_madd(y0x, half, zero); vf4 y1 = vec_nmsub(y0, y0x, one); y1 = vec_madd(y1, y0xh, y0x); y1 = vec_sel(y1, x, cmp); return y1; } extern "C" { float fn_00288918(float a, float b, vf4 p, vf4 q) { vf4 d = vec_sub(p, q); float r = vec_extract(vec_splat(sq(dt(d, d)), 0), 0); r -= a + b; return r < 1.0f ? 1.0f : r; } }
