from h33 import *
V=open(os.environ['S']+'/h46.py').read().split("V='''")[1].split("'''")[0].replace('struct A { int p; char* q; };','')
V=V.replace('struct V2 {','struct V2 { inline vf4 gx() const { return vec_splat(m, 0); } inline vf4 gz() const { return vec_splat(m, 2); }')
OP={'nor':'(vu4)vec_nor(vec_cmpgt(a, b), vec_cmpgt(a, b))','ge':'(vu4)vec_cmpge(b, a)'}
T={}
for on,(lt,tb) in {'n':('vec_nor(g, g)','vec_all_gt(m, (vu4)VF4(0.0f))'),'z':('vec_nor(g, g)','vec_all_gt(m, vec_splat_u32(0))'),'y':('vec_nor(g, g)','vec_all_gt((vu4)vec_splat(m, 0), (vu4)VF4(0.0f))')}.items():
  L=f'static inline vu4 le(vf4 a, vf4 b) {{ vu4 g = (vu4)vec_cmpgt(a, b); return {lt}; }}\nstatic inline bool tr(vu4 m) {{ return {tb}; }}\n'
  L+='static inline vu4 ge(vf4 a, vf4 b) { return le(b, a); }\nstruct A { char p[4544]; V2 lo; char q[32]; V2 hi; };\n'
  for bn,b in {'a':'if (tr(le(p->gx(), a->lo.gx()))) p->x(a->lo.gx()); XX (tr(ge(p->gx(), a->hi.gx()))) p->x(a->hi.gx()); if (tr(le(p->gz(), a->lo.gz()))) p->z(a->lo.gz()); XX (tr(ge(p->gz(), a->hi.gz()))) p->z(a->hi.gz());'}.items():
    for e in ('if','else if'):
      T[on+bn+e]=H+'}\n'+V+L+'extern "C" {\nvoid fn_00819838(A* a, V2* p) { '+b.replace('XX',e)+' }\n}\n'
if __name__=='__main__':
    go(0x819838,T,6); open('build/try/ke/cl.cpp','w').write(T['naif'])
