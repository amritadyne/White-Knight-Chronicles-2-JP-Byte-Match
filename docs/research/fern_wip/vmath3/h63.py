import h62; from h33 import *
D=h62.D; PM=h62.PM; C=h62.C
C+='''static inline const vm_mat4 app3(const vm_mat4& m, V3 s) { return vm_mat4(mulf(m.c0, vec_splat(s.m, 0)), mulf(m.c1, vec_splat(s.m, 1)), mulf(m.c2, vec_splat(s.m, 2)), m.c3); }
static inline void ip(vm_mat4& m, const V3& s) { m = app3(m, s); }
'''
T={}
Q={'1':'Q q = cq(a->q); V3 t = cv(a->t);','2':'vf4 q = cq(a->q).m; V3 t = cv(a->t);','3':'SV x = a->q; Q q = fn_000ba088(x); SV y = a->t; V3 t = fn_000ba014(y);'}
M={'i':'vm_mat4 m = m4(M3(QQ), t);','a':'vm_mat4 m; m = m4(M3(QQ), t);','r':'M3 r(QQ); vm_mat4 m = m4(r, t);','c':'vm_mat4 m(m4(M3(QQ), t));'}
A={'a':'m = app(m, cv(a->s)); return m;','b':'V3 s = cv(a->s); m = app(m, s); return m;','c':'ip(m, cv(a->s)); return m;','d':'V3 s = cv(a->s); m = app3(m, s); return m;','e':'return app(m, cv(a->s));','f':'SV z = a->s; V3 s = fn_000ba014(z); m = app3(m, s); return m;','g':'V3 s = cv(a->s); vm_vec4 x = mulf(m.c0, vec_splat(s.m, 0)), y = mulf(m.c1, vec_splat(s.m, 1)), w = mulf(m.c2, vec_splat(s.m, 2)); m.c0 = x; m.c1 = y; m.c2 = w; return m;'}
for (qn,q),(mn,m),(an,ap) in itertools.product(Q.items(),M.items(),A.items()):
  for dn,d in {'c':D,'n':h62.D2}.items():
    b=q+' '+m.replace('QQ','q' if qn=='2' else 'q.m')+' '+ap
    T[qn+mn+an+dn]=H+'}\n'+PM+d.replace('V3 fn_','extern "C" V3 fn_').replace('\nQ fn_','\nextern "C" Q fn_')+C+'extern "C" {\nvm_mat4 fn_000bb134(const TR* a) { '+b+' }\n}\n'
    if qn=='1':
      e=('const vm_mat4& F(vm_mat4& o, const TR* a) { '+b+' }\n}\n').replace('F(','fn_000bb134(').replace('vm_mat4 m = ','o = ').replace('vm_mat4 m;','').replace('vm_mat4 m(m4(M3(q.m), t));','new (&o) vm_mat4(m4(M3(q.m), t));').replace(' m = ',' o = ').replace('(m,','(o,').replace('return m;','return o;').replace('m.c','o.c')
      if 'new (' not in e: T['o'+mn+an+dn]=T[qn+mn+an+dn].split('vm_mat4 fn_000bb134(')[0]+e
if __name__=='__main__':
    go(0xbb134,T,10); R=sorted(E3(0xbb134,T)); open('build/try/ke/bb.cpp','w').write(T[R[0][1]])
