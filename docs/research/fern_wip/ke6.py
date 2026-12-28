from hv1 import *; import itertools
s=open(S+'/hp/ke2a.cpp').read(); init('00c8a870',s); J=[]
i=s.index('static inline int le('); e=s.index('static inline float d4')
G=['{ const U4 o = (U4)vec_splat_s32(-1); const V4 d = vec_andc(vec_sub(a, b), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return vec_all_eq(m, o); }',
'{ const V4 u = sp(t); const V4 d = vec_andc(vec_sub(a, b), (V4)sg); U4 m = (U4)vec_cmpge(u, d); m = vec_or(mk[N], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); }',
'{ V4 d = vec_sub(a, b); d = vec_andc(d, (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return vec_all_lt((I4)m, (I4)ZERO()); }',
'{ const V4 d = vec_andc(vec_sub(a, b), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return vec_all_eq((vector signed char)m, vec_splat_s8(-1)); }',
'{ const V4 d = vec_andc(vec_sub(a, b), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return !vec_any_ne(m, (U4)vec_splat_s32(-1)); }',
'{ const V4 d = vec_andc(vec_sub(a, b), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return __builtin_altivec_vcmpequw_p(2, (I4)m, vec_splat_s32(-1)); }']
Bd=s[e:]; 
B=[Bd,Bd.replace('return le4(q, p, t) != 0;','return hkBool(le4(q, p, t));'),Bd.replace('if (!le(a.t, b.t, t)) return false; if (!le(a.s, b.s, t)) return false;','if (!le(a.t, b.t, t) || !le(a.s, b.s, t)) return false;')]
Mk=[s[:i],s[:i].replace('extern const U4 sg;','extern U4 sg;'),s[:i].replace('extern const U4 sg;','extern const V4 sg;')]
for (g,G_),(b,bd),(m,M) in itertools.product(enumerate(G),enumerate(B),enumerate(Mk)):
  for k in range(3):
    H=['V4 a, V4 b, float t','const V4& a, const V4& b, float t','V4 a, V4 b, const float& t'][k]
    J.append((M+'static inline int le(%s) '%H+G_.replace('N]','14]')+'\nstatic inline int le4(%s) '%H+G_.replace('N]','15]')+'\n'+bd,(g,b,m,k)))
ev(J,out='hp/ke6',top=8); raw(open(S+'/hp/ke6.cpp').read(),n=0,m=30)
