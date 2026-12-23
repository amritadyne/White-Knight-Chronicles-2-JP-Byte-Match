import lc5; from lc5 import *
F.clear()
for o in ('f34 f30 f2c f28 f38 f24','f38 f34 f30 f2c f28 f24','f34 f30 f2c f28 f24 f38','f24 f38 f34 f30 f2c f28'):
 for h in ('','u32 x','void* x'):
  for r in ('int f10, f14; Ar<int> a18; B0() : f10(0), f14(0) {}','P3 f10; Ar<int> a18; B0() {}','int f10, f14; Ar<int> a18; B0() { f10 = 0; f14 = 0; }','int f10, f14; Ap<int> a18; B0() : f10(0), f14(0) {}'):
   for cv in ('A','B'):
    if h and cv=='B': continue
    t=B8+AR3+BB.replace('int f10, f14; Ar<int> a18; B0() : f10(0), f14(0) {}',r)+D%('',' '.join(x+' = 0;' for x in o.split()))
    if cv=='B': t=t.replace('struct Cv : B0 { ','struct B2 : B0 { B2() {} };\nstruct Cv : B2 { ')
    both('00b23d9c','00b23e40','|'.join((o[:7],h,r[:12]+r[-22:],cv)),t.replace('Cv();',f'Cv({h});',1).replace('Cv::Cv()',f'Cv::Cv({h})'),'Cv',{'':'v','u32 x':'j','void* x':'Pv'}[h])
K=[]
for a in ('Ar<int>','Ap<int>'):
 for l0 in ('int f8; ','P1 f8; '):
  for y in itertools.permutations(('f24 = 0;','f28 = 1;')+(('f8 = 0;',) if l0[0]=='i' else ())):
   for e in ('{}',';'):
    for ex in ('','B1'):
     t=B8+AR3+'struct P1 { int a; P1() : a(0) {} };\nstruct B0 : stub_C { %s%s ac; %s a18; B0() {} virtual ~B0() %s };\n'%(l0,a,a,e)
     if ex: t+='struct B1 : B0 { int f24; bool f28; P3 a2c; B1() {} };\nstruct Cv : B1 { Cv(); virtual ~Cv(); };\n'
     else: t+='struct Cv : B0 { int f24; bool f28; P3 a2c; Cv(); virtual ~Cv(); };\n'
     both('00b6b4b4','00b6b540',a+l0[0]+' '.join(x[:3]+x[-2] for x in y)+e+ex,t+'Cv::Cv() { %s }\n'%' '.join(y),'Cv')
if __name__=='__main__': main()
