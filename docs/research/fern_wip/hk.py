# building blocks of hkVector4 variants
def cls(R):
    simd=R([0,1])
    S='struct SR { vf4 v; inline SR() {} inline SR(vf4 x) : v(x) {} inline SR(float x) { hk_quad q; q.f[0] = x; v = vec_splat(q.v, 0); } inline operator float() const { return hk_elem(v, 0); } };\n' if simd else 'typedef vf4 SR;\n'
    val='s.v' if simd else 's'
    mul=R(['SPLAT','vec_splat(SPLAT, 0)'])
    ZERO=R(['VF4(0.0f)','(vf4)vec_splat_u32(0)','zero()'])
    x=R(['{ vf4 yzx = vec_perm(a.m, a.m, YZX); vf4 bz = vec_perm(b.m, b.m, ZXY); vf4 az = vec_perm(a.m, a.m, ZXY); vf4 by = vec_perm(b.m, b.m, YZX); m = vec_nmsub(az, by, vec_madd(yzx, bz, ZERO)); }',
         '{ m = cross3(a.m, b.m); }',
         '{ m = vec_nmsub(vec_perm(a.m, a.m, ZXY), vec_perm(b.m, b.m, YZX), vec_madd(vec_perm(a.m, a.m, YZX), vec_perm(b.m, b.m, ZXY), ZERO)); }',
         '{ vf4 az = vec_perm(a.m, a.m, ZXY); vf4 by = vec_perm(b.m, b.m, YZX); vf4 yzx = vec_perm(a.m, a.m, YZX); vf4 bz = vec_perm(b.m, b.m, ZXY); m = vec_nmsub(az, by, vec_madd(yzx, bz, ZERO)); }',
         '{ vf4 t1 = vec_madd(vec_perm(a.m, a.m, YZX), vec_perm(b.m, b.m, ZXY), ZERO); m = vec_nmsub(vec_perm(a.m, a.m, ZXY), vec_perm(b.m, b.m, YZX), t1); }'])
    dot=R(['{ return hk_dot3(m, o.m); }','{ vf4 t = vec_madd(m, o.m, ZERO); vf4 r = vec_add(t, vec_sld(t, t, 8)); return vec_add(r, vec_sld(t, t, 4)); }','{ vf4 t = vec_madd(m, o.m, ZERO); vf4 t1 = vec_sld(t, t, 4); vf4 t2 = vec_sld(t, t, 8); return vec_add(vec_add(t, t2), t1); }','{ vf4 t = vec_madd(m, o.m, ZERO); return vec_add(vec_add(t, vec_sld(t, t, 8)), vec_sld(t, t, 4)); }'])
    rs=R(['{ return hk_rsqrt(x); }',
          '{ vf4 y = vec_rsqrte(x); vf4 r = vec_madd(vec_nmsub(x, vec_madd(y, y, ZERO), ONE), vec_madd(y, HALF, ZERO), y); return vec_sel(r, ZERO, vec_cmpeq(ZERO, x)); }',
          '{ vf4 y = vec_rsqrte(x); vf4 yy = vec_madd(y, y, ZERO); vf4 h = vec_madd(y, HALF, ZERO); vf4 r = vec_madd(vec_nmsub(x, yy, ONE), h, y); return vec_sel(r, ZERO, vec_cmpeq(ZERO, x)); }',
          '{ vf4 z = ZERO; vf4 y = vec_rsqrte(x); vu4 c = (vu4)vec_cmpeq(z, x); vf4 h = vec_madd(y, HALF, z); vf4 yy = vec_madd(y, y, z); vf4 r = vec_nmsub(x, yy, ONE); r = vec_madd(r, h, y); return vec_sel(r, z, c); }',
          '{ vf4 half = HALF; vf4 one = ONE; vf4 y = vec_rsqrte(x); vf4 yy = vec_madd(y, y, ZERO); vf4 h = vec_madd(y, half, ZERO); vf4 r = vec_madd(vec_nmsub(x, yy, one), h, y); return vec_sel(r, ZERO, vec_cmpeq(ZERO, x)); }',
          '{ vf4 one = ONE; vf4 half = HALF; vf4 y = vec_rsqrte(x); vf4 yy = vec_madd(y, y, ZERO); vf4 h = vec_madd(y, half, ZERO); vf4 r = vec_madd(vec_nmsub(x, yy, one), h, y); return vec_sel(r, ZERO, vec_cmpeq(ZERO, x)); }'])
    t=S+'''static inline vf4 zero() { return VF4(0.0f); }
#define YZX (vector unsigned char){4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 12, 13, 14, 15}
#define ZXY (vector unsigned char){8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 12, 13, 14, 15}
#define ONE VF4(1.0f)
#define HALF VF4(0.5f)
#define ZERO '''+ZERO+'''
static inline vf4 rsq(vf4 x) '''+rs+'''
struct HV { vf4 m; inline HV() {}
 inline void setSub4(const HV& a, const HV& b) { m = vec_sub(a.m, b.m); }
 inline void setAdd4(const HV& a, const HV& b) { m = vec_add(a.m, b.m); }
 inline void add4(const HV& a) { m = vec_add(m, a.m); }
 inline void sub4(const HV& a) { m = vec_sub(m, a.m); }
 inline void setMul4(SRP s, const HV& a) { m = vec_madd(a.m, VAL, ZERO); }
 inline void mul4(SRP s) { m = vec_madd(m, VAL, ZERO); }
 inline void setCross(const HV& a, const HV& b) '''+x+'''
 inline SR dot3(const HV& o) const '''+dot+'''
 inline SR lengthInverse3() const { return rsq(dot3(*this)); }
 inline void normalize3() { mul4(LI); }
};
'''.replace('LI',R(['lengthInverse3()','vec_splat(rsq(dot3(*this)DV), 0)','vec_splat(rsq(hk_dot3(m, m)), 0)']).replace('DV','.v' if simd else ''))
    return t.replace('SRP',R(['SR','const SR&'])).replace('VAL',R([val,'vec_splat(%s, 0)'%val]))
