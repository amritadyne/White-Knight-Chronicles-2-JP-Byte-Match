import lf2; from lf2 import *
Z=dict(F['00b31514']); F.clear()
for k,s in Z.items():
    if '320int' not in k: continue
    for n,(a,b) in enumerate((('Vd<E8> a4[2];','struct W2 { Vd<E8> a[2]; } a4;'),('Vd<E8> a4[2];','struct W2 { Vd<E8> a[2]; ~W2() {} } a4;'),('a4[2];','a4[2]; void st() { fn_01059308(h); fn_01059408(h); fn_00bcdc40(h); }'))):
      t=s.replace(a,b)
      if n==2: t=t.replace('{ fn_01059308(h); fn_01059408(h); fn_00bcdc40(h); }\n//','{ st(); }\n//')
      A_('00b31514',k+str(n),t)
    t=s.replace('struct Tx { u32 h; Vd<E8> a4[2]; ~Tx(); };','struct Th { u32 h; ~Th() { fn_01059308(h); fn_01059408(h); fn_00bcdc40(h); } };\nstruct Tx { Vd<E8>* q() { return a4; } u32 h; Vd<E8> a4[2]; ~Tx(); };')
    A_('00b31514',k+'3',t)
    for n,x in enumerate(('u32* p = &h; fn_01059308(*p); fn_01059408(*p); fn_00bcdc40(*p);','fn_01059308(h); { u32 z = h; fn_01059408(z); } fn_00bcdc40(h);','if (this) { fn_01059308(h); fn_01059408(h); fn_00bcdc40(h); }')):
      A_('00b31514',k+'x%d'%n,s.replace('{ fn_01059308(h); fn_01059408(h); fn_00bcdc40(h); }\n//','{ '+x+' }\n//'))
P2Z='struct Pz { int a, b; Pz() {} void z() { a = 0; b = 0; } void y() { b = 0; a = 0; } };\n'
for v in ('{}',';'):
 for i in ('',' : f10(1)'):
  for z in ('P2 a1c;','P3 a1c;','Pz a1c;'):
   for y in itertools.permutations(('a8.z();','f18 = 0;')+(('a1c.y();',) if z[:2]=='Pz' else ())+(('f10 = 1;',) if not i else ())):
     both('00b0c968','00b0c9dc',v[0]+i+z+' '.join(y),B8+AR3+P2Z+'struct B0 : stub_C { B0() {} virtual ~B0() %s };\nstruct Cv : B0 { Pz a8; int f10, f14, f18; %s Cv(); virtual ~Cv(); };\nCv::Cv()%s { %s }\n'%(v,z,i,' '.join(y)),'Cv')
if __name__=='__main__': main()
