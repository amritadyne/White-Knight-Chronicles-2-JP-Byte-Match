from h33 import *
D={'n':'','f':'static inline float ln(vf4 v) { return vec_extract(sqrtf4(dot3(v, v)), 0); }\n','fr':'static inline float ln(const vf4& v) { return vec_extract(sqrtf4(dot3(v, v)), 0); }\n',
'x':'static inline float xf(vf4 v) { float f = __builtin_vec_ext_v4sf(v, 0); return f; }\nstatic inline float ln(vf4 v) { return xf(sqrtf4(dot3(v, v))); }\n',
'c':'struct FV { vf4 m; inline FV(vf4 v) : m(v) {} inline operator float() const { return vec_extract(m, 0); } };\nstatic inline float ln(vf4 v) { return FV(sqrtf4(dot3(v, v))); }\n',
'cr':'struct FV { vf4 m; inline FV(vf4 v) { m = v; } inline FV(const FV& o) { m = o.m; } inline float f() const { return vec_extract(m, 0); } inline operator float() const { return f(); } };\nstatic inline const FV lv(vf4 v) { return FV(sqrtf4(dot3(v, v))); }\nstatic inline float ln(vf4 v) { return lv(v); }\n',
's':'static inline float ln(vf4 v) { vf4 d = dot3(v, v); vf4 r = sqrtf4(d); float f = vec_extract(r, 0); return f; }\n'}
D['n']=D['s']
B={'a':'float d = ln(vec_sub(p, q)) - (a + b); if (d < 1.0f) d = 1.0f; return d;','b':'float d = ln(vec_sub(p, q)) - (a + b); return d < 1.0f ? 1.0f : d;','c':'float d = ln(vec_sub(p, q)); d -= a + b; if (d < 1.0f) d = 1.0f; return d;','d':'float d = ln(vec_sub(p, q)) - (a + b); if (d < 1.0f) return 1.0f; return d;','e':'float s = a + b; float d = ln(vec_sub(p, q)) - s; return (d >= 1.0f) ? d : 1.0f;'}
T={}
for (dn,d),(bn,b) in itertools.product(D.items(),B.items()): T[dn+bn]=H+d+'float fn_00288918(vf4 p, vf4 q, float a, float b) { '+b+' }\n}\n'
go(0x288918,T); r=dict((k,t) for k,t in T.items())
print(re.findall(r'(?m)^.*',open(os.environ['S']+'/da.py').read())[0][:10])
T={}
for (dn,d) in D.items():
  for bn,b in {'a':'float f = ln(vec_sub(a->p1.v, a->p0.v)); a->x = f; a->y = f * 0.3333333432674408f;','b':'a->x = ln(vec_sub(a->p1.v, a->p0.v)); a->y = a->x * 0.3333333432674408f;','c':'vf4 d = vec_sub(a->p1.v, a->p0.v); float f = ln(d); a->x = f; a->y = f * 0.3333333432674408f;','d':'float f = ln(vec_sub(a->p1.v, a->p0.v)); a->x = f; a->y = f / 3.0f;'}.items():
    T[dn+bn]=H+d+'struct A { char p[224]; hk_col p0; hk_col p1; char q[56]; float x; float y; };\nvoid fn_0053d610(A* a) { '+b+' }\n}\n'
go(0x53d610,T); open('build/try/ke/d6.cpp','w').write(T['ca'])
