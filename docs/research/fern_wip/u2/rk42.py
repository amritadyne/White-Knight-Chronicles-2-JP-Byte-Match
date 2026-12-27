from rf1 import *
import tryd
s=open(S+'/keep/qz_00b2ea18.cpp').read(); V=[];N=[]
o='void f(Sb* b) {'; print(s.count(o),'fn_00b31fa8(&b->l);' in s)
for t,q in (('Sb* b','P2Sb'),('const Sb* c','PK2Sb'),('void* c','Pv'),('Sb& c','R2Sb'),('u32 c','j')):
 for c in ('fn_00b31fa8(&b->l);','{ const Sb* k = b; fn_00b31fa8((Ls*)k); }','((const Sb*)b)->dl();','((Ls*)b)->dd();','((const Ls*)b)->d2();','fn_00b31fa8((Ls*)CC);'):
  for en in ('b->en();','((const Sb*)b)->e2();'):
   pre='' if t=='Sb* b' else 'Sb* b = (Sb*)%sc; '%('&' if '&' in t else '')
   x=s.replace(o,'void f(%s) { %s'%(t,pre)).replace('fn_00b31fa8(&b->l);',c.replace('CC','b' if not pre else ('&c' if '&' in t else 'c'))).replace('b->en();',en).replace('_Z1fP2Sb','_Z1f'+q)
   x=x.replace('struct Ls { ','struct Ls { void dd() { fn_00b31fa8(this); } void d2() const { fn_00b31fa8((Ls*)this); } ',1).replace('void en()','void dl() const { fn_00b31fa8((Ls*)&l); } void e2() const { ((Sb*)this)->en(); } void en()')
   V.append(x); N.append((t,c,en))
for fl in (['-O3'],['-O2']):
 r=tryd.score('00b2ea18',V,fl); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:600]); open(S+'/u2/ea18.cpp','w').write(V[i])
