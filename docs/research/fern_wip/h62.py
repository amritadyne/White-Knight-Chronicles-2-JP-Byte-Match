from h33 import *
from h43 import P as PP
PM=PP.replace('WW','vsplat(w)').replace('struct N {','struct NN {')
D='''struct Q { vf4 m; inline Q() {} inline Q(vf4 v) : m(v) {} };
struct SV { vf4 m; inline SV() {} inline SV(const SV& o) { m = o.m; } };
struct TR { SV t, q, s; };
V3 fn_000ba014(const SV& v);
Q fn_000ba088(const SV& v);
static inline void scl(vm_mat4& m, V3 s) { m.c0 = mulf(m.c0, vec_splat(s.m, 0)); m.c1 = mulf(m.c1, vec_splat(s.m, 1)); m.c2 = mulf(m.c2, vec_splat(s.m, 2)); }
static inline vm_mat4 app2(const vm_mat4& m, V3 s) { return vm_mat4(mulf(m.c0, vec_splat(s.m, 0)), mulf(m.c1, vec_splat(s.m, 1)), mulf(m.c2, vec_splat(s.m, 2)), m.c3); }
'''
D2=D.replace('inline SV(const SV& o) { m = o.m; }','')
C='static inline V3 cv(SV v) { return fn_000ba014(v); }\nstatic inline Q cq(SV v) { return fn_000ba088(v); }\n'
T={}
for dn,d in {'c':D,'n':D2}.items():
 for sn,sg in {'v':'vm_mat4 F(const TR* a)','o':'vm_mat4* F(vm_mat4* o, const TR* a)'}.items():
  for bn,b in {'a':'Q q = cq(a->q); V3 t = cv(a->t); vm_mat4 m = m4(M3(q.m), t); scl(m, cv(a->s)); return m;',
   'b':'vm_mat4 m; Q q = cq(a->q); V3 t = cv(a->t); m = m4(M3(q.m), t); V3 s = cv(a->s); scl(m, s); return m;',
   'c':'Q q = cq(a->q); V3 t = cv(a->t); vm_mat4 m = m4(M3(q.m), t); V3 s = cv(a->s); m.c0 = mulf(m.c0, vec_splat(s.m, 0)); m.c1 = mulf(m.c1, vec_splat(s.m, 1)); m.c2 = mulf(m.c2, vec_splat(s.m, 2)); return m;',
   'd':'SV x = a->q; vf4 q = fn_000ba088(x).m; SV y = a->t; V3 t = fn_000ba014(y); vm_mat4 m = m4(M3(q), t); SV z = a->s; V3 s = fn_000ba014(z); scl(m, s); return m;',
   'e':'vf4 q = cq(a->q).m; vm_mat4 m = m4(M3(q), cv(a->t)); m = app2(m, cv(a->s)); return m;'}.items():
    if sn=='o': b=b.replace('vm_mat4 m = ','*o = ').replace('vm_mat4 m;','').replace(' m = ',' *o = ').replace('scl(m','scl(*o').replace('m.c','o->c').replace('s.m','S_').replace('S_','s.m').replace('app2(m','app2(*o').replace('return m;','return o;').replace('q.m)','q.m)')
    T[dn+sn+bn]=H+'}\n'+PM+d.replace('V3 fn_','extern "C" V3 fn_').replace('\nQ fn_','\nextern "C" Q fn_')+C+'extern "C" {\n'+sg.replace('F(','fn_000bb134(')+' { '+b+' }\n}\n'
if __name__=='__main__':
    go(0xbb134,T,8); R=sorted(E3(0xbb134,T)); open('build/try/ke/bb.cpp','w').write(T[R[0][1]])
