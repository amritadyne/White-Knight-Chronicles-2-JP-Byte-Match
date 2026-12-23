import os
exec(open(os.environ['S']+'/helpers.py').read())
def gen(R):
    t=head(R)
    t+=R(['struct V3 { vf4 m; inline V3() {} inline V3(vf4 v) { m = v; } inline V3(const V3& o) { m = o.m; } inline V3 operator-(const V3& o) const { return V3(vec_sub(m, o.m)); } inline FV e(int n) const { return FV(vec_splat(m, n)); } inline float x() const { return EXT(m, 0); } inline float z() const { return EXT(m, 2); } };\n',
     'struct V3 { vf4 m; inline V3() {} inline V3(vf4 v) { m = v; } inline V3 operator-(const V3& o) const { return V3(vec_sub(m, o.m)); } inline float x() const { return EXT(m, 0); } inline float z() const { return EXT(m, 2); } };\n',
     'struct V3 { union { vf4 m; float f[4]; }; inline V3() {} inline V3(vf4 v) { m = v; } inline V3 operator-(const V3& o) const { return V3(vec_sub(m, o.m)); } inline float x() const { return EXT(m, 0); } inline float z() const { return EXT(m, 2); } };\n']).replace('EXT',R(['vec_extract','__builtin_vec_ext_v4sf']))
    t+='extern "C" float fn_00bc2f20(float, float);\nstruct A { char p[224]; V3 e0, f0; };\n'
    t+=R(['static inline float at2(float a, float b) { return fn_00bc2f20(a, b); }','static inline float at2(float a, float b) { float r = fn_00bc2f20(a, b); return r; }'])+'\n'
    t+=R(['static inline float yaw(const V3& v) { return at2(v.z(), v.x()); }','static inline float yaw(V3 v) { return at2(v.z(), v.x()); }','static inline float yaw(V3 v) { float x = v.x(); float z = v.z(); return at2(z, x); }','static inline float yaw(V3 v) { float z = v.z(); float x = v.x(); return at2(z, x); }','static inline float yaw(vf4 v) { return at2(__builtin_vec_ext_v4sf(v, 2), __builtin_vec_ext_v4sf(v, 0)); }\nstatic inline float yaw(const V3& v) { return yaw(v.m); }'])+'\n'
    b=R(['return yaw(a->e0 - a->f0);','V3 d = a->e0 - a->f0; return yaw(d);','V3 d(a->e0); d = d - a->f0; return yaw(d);','V3 e = a->e0; V3 f = a->f0; return yaw(e - f);','V3 f = a->f0; V3 e = a->e0; return yaw(e - f);','V3 f = a->f0; V3 e = a->e0; V3 d = e - f; return at2(d.z(), d.x());','V3 d = a->e0 - a->f0; float x = d.x(); float z = d.z(); return at2(z, x);','V3 d; d = a->e0 - a->f0; return yaw(d);'])
    return t+'extern "C" float fn_005363a8(A* a) {\n    '+b+'\n}\n'
