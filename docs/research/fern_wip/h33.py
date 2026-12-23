from h26 import *
import os
def save(a,t): open(os.environ['S']+f'/ok2/{a:08x}.cpp','w').write(t); print('saved %08x'%a)
def go(a,T,n=4):
    r=E3(a,T)
    for z in r[:n]: print(z)
    if r and r[0][0]==0: save(a,T[r[0][1]])
H='#include "wkc2.h"\nextern "C" {\n#include "wkc2_vmath.h"\n'
if __name__=='__main__':
    T={}
    A0='struct A0 { int f_0; char p[12]; int f_10; char q[76]; hk_col f_60; char r[112]; hk_col f_e0; char s[128]; hk_col f_170; };\n'
    for an,(A2,o) in {'m':('struct A2 { hk_col p; hk_col n; float d; };\n','a2->n.v'),'ix':('struct A2 { hk_col p; hk_col n; float d; };\n','(&a2->p)[1].v'),'arr':('struct A2 { hk_col p[2]; float d; };\n','a2->p[1].v')}.items():
      for how in range(4):
        se='static inline void sn(A2* a2, const hk_col& v) { %s = v.v; }\nstatic inline void se(hk_col* o, const hk_col& v) { o->v = v.v; }\nstatic inline void sm(hk_col* o, const hk_col& a, const hk_col& b, vf4 s) { o->v = vec_madd(b.v, s, a.v); }\nstatic inline void smf(hk_col* o, const hk_col& a, const hk_col& b, const hk_col& s) { o->v = vec_madd(b.v, vec_splat(s.v, 3), a.v); }\n'%o
        ad='&'+o[:-2]
        def S_(x): return [f'{o} = a0->{x}.v;',f'sn(a2, a0->{x});',f'se({ad}, a0->{x});',f'{o[:-2]} = a0->{x};'][how]
        for md in range(3):
          m=[f'{o} = vec_madd(a1->p.v, vec_splat(a1->p.v, 3), a0->f_e0.v);',f'sm({ad}, a0->f_e0, a1->p, vec_splat(a1->p.v, 3));',f'smf({ad}, a0->f_e0, a1->p, a1->p);'][md]
          for pn,p in {'v':'a2->p.v = a1->p.v;' if an!='arr' else 'a2->p[0].v = a1->p.v;','c':'a2->p = a1->p;' if an!='arr' else 'a2->p[0] = a1->p;'}.items():
            for bn,b in {'1':f'if (a0->f_0 == 1) {{ {S_("f_60")} }} else if (a0->f_10 == 1) {{ {m} }} else {{ {S_("f_170")} }}','2':f'if (a0->f_0 == 1) {S_("f_60")} else {{ if (a0->f_10 != 1) {{ {S_("f_170")} return; }} {m} }}','3':f'if (a0->f_0 != 1) {{ if (a0->f_10 != 1) {{ {S_("f_170")} return; }} {m} return; }} {S_("f_60")}'}.items():
              for dn,dd in {'f':'a2->d = ((float*)a1)[3];','l':''}.items():
                for refs in (0,1):
                  t=f'void fn_00e9ed44(A0* a0, A2* a1, A2* a2) {{ {dd} {p} {"" if dd else "a2->d = ((float*)a1)[3];"} {b} }}\n}}\n'
                  if refs: t=t.replace('a2->','a2.').replace('A2* a2','A2& a2').replace('sn(a2','sn(&a2')
                  T[f'{an}{how}{md}{pn}{bn}{dn}{refs}']=H+A0+A2+se+t
    go(0xe9ed44,T)
    open('build/try/ke/ed.cpp','w').write(T['ix02c1f0'])
