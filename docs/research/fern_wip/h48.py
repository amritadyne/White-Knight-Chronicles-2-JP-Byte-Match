from h33 import *
Z='VF4(0.0f)'
T={}
SETS={'ptr':('static inline void sx(vf4* p, vf4 w) { vf4 m = vec_sld(*p, *p, 0); m = vec_sld(m, w, 4); *p = vec_sld(m, m, 12); }\nstatic inline void sy(vf4* p, vf4 w) { vf4 m = vec_sld(*p, *p, 4); m = vec_sld(m, w, 4); *p = vec_sld(m, m, 8); }\n','sx(&v, {z}); sy(&v, {z});'),
'ref':('static inline void sx(vf4& p, vf4 w) { p = vec_sld(p, p, 0); p = vec_sld(p, w, 4); p = vec_sld(p, p, 12); }\nstatic inline void sy(vf4& p, vf4 w) { p = vec_sld(p, p, 4); p = vec_sld(p, w, 4); p = vec_sld(p, p, 8); }\n','sx(v, {z}); sy(v, {z});'),
'val':('static inline vf4 sx(vf4 p, vf4 w) { p = vec_sld(p, p, 0); p = vec_sld(p, w, 4); return vec_sld(p, p, 12); }\nstatic inline vf4 sy(vf4 p, vf4 w) { p = vec_sld(p, p, 4); p = vec_sld(p, w, 4); return vec_sld(p, p, 8); }\n','v = sx(v, {z}); v = sy(v, {z});'),
'as':('static inline void sx(vf4& p, vf4 w) { __asm__("vsldoi %0,%0,%0,0" : "+v"(p)); }\n','')}
for sn,(d,u) in list(SETS.items())[:3]:
  u=u.replace('{z}',Z)
  for tn,ty in {'r':'vf4 F(A* a, vf4 v)','n':'void F(A* a, vf4 v)','w':'void F(A* a, vf4 v)'}.items():
    ret='return v;' if tn=='r' else ''
    for bn,b in {'a':f'if (!a->q) {{ {u} }} {ret}','b':f'if (a->q) {ret or "return;"} {u} {ret}','c':f'vf4* p = &v; if (!a->q) {{ {u} *p = v; }} {ret}','d':f'if (!a->q) {{ {u} *(vf4*)&v = v; }} {ret}','u':f'use(&v); if (!a->q) {{ {u} }} {ret}'}.items():
      dd=d+'static inline void use(vf4* p) {}\n'
      T[sn+tn+bn]=H+dd+'struct A { int p; char* q; };\n'+ty.replace('F(','fn_0040ffe8(').replace('vf4 v)','volatile vf4 v)' if tn=='zz' else 'vf4 v)')+' { '+b+' }\n}\n'
if __name__=='__main__':
  go(0x40ffe8,T,8)
  import h47
