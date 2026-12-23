import h57; from h33 import *
t=h57.T['a']; T={}
n=' vf4 i3 = neg(t.c3.m);\n'
t2='vf4 t2 = cross3(t.c0.m, t.c1.m);'; t0='vf4 t0 = cross3(t.c1.m, t.c2.m);'; t1='vf4 t1 = cross3(t.c2.m, t.c0.m);'
for on,o in {'201':t2+' '+t0+' '+t1,'012':t0+' '+t1+' '+t2,'021':t0+' '+t2+' '+t1,'102':t1+' '+t0+' '+t2,'210':t2+' '+t1+' '+t0,'120':t1+' '+t2+' '+t0}.items():
  for nn,ng in {'n':'neg(t.c3.m)','h':'negatef4(t.c3.m)','r':'vec_xor((vf4)vec_sl((vu4)vec_splat_s32(-1), (vu4)vec_splat_s32(-1)), t.c3.m)'}.items():
    for pn in range(4):
      x=t.replace(t2+' '+t0+' '+t1,'@@'); assert x!=t
      x=x.replace(n,'')
      N=' vf4 i3 = '+ng+';\n'
      if pn==0: x=x.replace('@@',N+o)
      if pn==1: x=x.replace('@@',o+N)
      if pn==2: x=x.replace('@@',o).replace(' vf4 t3 = vec_mergeh(t0, t2);',N+' vf4 t3 = vec_mergeh(t0, t2);')
      if pn==3: x=x.replace('@@',o).replace(' vf4 i0 = vec_mergeh(t3, t1);',N+' vf4 i0 = vec_mergeh(t3, t1);')
      T[on+nn+str(pn)]=x
go(0xb65280,T,6)
from collections import Counter
print(Counter(r[0] for r in E3(0xb65280,T)))
t=h57.T['a']; T={}
F={'s':'(vf4)vec_sl((vu4)vec_splat_s32(-1), (vu4)vec_splat_s32(-1))','v':'({ vu4 k = (vu4)vec_splat_s32(-1); (vf4)vec_sl(k, k); })','c':'((vf4)(vu4){0x80000000,0x80000000,0x80000000,0x80000000})','z':'VF4(-0.0f)','i':'(vf4)vec_sl(vec_splat_s32(-1), vec_splat_u32(-1))'}
for k,f in F.items():
  for m,e in {'a':f'vec_xor(a, {f})','b':f'vec_xor({f}, a)','w':f'(vf4)vec_xor((vu4)a, (vu4){f})'}.items():
    y=re.sub(r'static inline vf4 neg\(vf4 a\) \{.*\}\n',lambda _:'static inline vf4 neg(vf4 a) { return '+e+'; }\n',t); T[k+m]=y
    # negate after x,y,z: subtract in the products
    T[k+m+'2']=y.replace('vf4 i3 = neg(t.c3.m);\n','').replace('vf4 x = vec_splat(i3, 0);','vf4 i3 = neg(t.c3.m); vf4 x = vec_splat(i3, 0);')
    T[k+m+'3']=y.replace('vf4 i3 = neg(t.c3.m);\n','V3 n3; n3.m = neg(t.c3.m); vf4 i3 = n3.m;\n')
go(0xb65280,T,8)
print([(r[0],r[1]) for r in E3(0xb65280,T)])
