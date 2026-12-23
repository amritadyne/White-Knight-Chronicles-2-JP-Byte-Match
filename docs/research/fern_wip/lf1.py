import ld5; from ld5 import *
F.clear()
for v in ('{}',';'):
 for a in ('P2 a8;','P3 a8;','Bf a8;','Pn<char> a8;'):
  for z in ('P2 a1c;','P3 a1c;','Bf a1c;','Pn<int> a1c;'):
   for i,(x,y) in enumerate(((' : f10(1), f18(0)',''),('','f10 = 1; f18 = 0;'),('','f18 = 0; f10 = 1;'))):
    for m in ('','b'):
     h='struct B0 : stub_C { B0() {} virtual ~B0() %s };\n'%v if not m else 'struct B0 : stub_C { %s int f10; B0() : f10(1) {} virtual ~B0() %s };\n'%(a,v)
     x2=x.replace('f10(1), ','') if m else x; y2=y.replace('f10 = 1; ','').replace(' f10 = 1;','') if m else y
     both('00b0c968','00b0c9dc',v[0]+a+z+str(i)+m,B8+AR3+h+'struct Cv : B0 { %s int f14, f18; %s Cv(); virtual ~Cv(); };\nCv::Cv()%s { %s }\n'%('' if m else a+' int f10;',z,x2,y2),'Cv')
AM='struct Am : stub_C { Bf b; Am() {} };\nstruct A0 : Am { A0() {} virtual ~A0() {} };\n'
A1='struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\nstruct B0 : A0 { B0() {} virtual ~B0() {} };\n'
A2='struct A0 : stub_C { Bf b; A0() {} virtual ~A0(); };\nstruct B0 : A0 { B0() {} virtual ~B0(); };\n'
A3='struct A0 : stub_C { Bf b; A0() {} };\nstruct Ax0 : A0 { Ax0() {} virtual ~Ax0() {} };\nstruct B0 : Ax0 { B0() {} virtual ~B0() {} };\n'
LP={'a':'for (int i = 0; i < 4; i++) { f10[i] = K; f20[i] = 0; f30[i] = 0; f40[i] = 0; }','b':'for (int i = 0; i < 3; i++) { f10[i] = K; f20[i] = 0; f30[i] = 0; f40[i] = 0; } f20[3] = 0; f30[3] = 0;','c':'for (int i = 0; i < 3; i++) { f10[i] = K; } for (int i = 0; i < 4; i++) { f20[i] = 0; f30[i] = 0; f40[i] = 0; }','d':'for (int i = 0; i < 4; i++) { if (i < 3) f10[i] = K; f20[i] = 0; f30[i] = 0; f40[i] = 0; }','e':'for (int i = 0; i < 4; i++) { f20[i] = 0; f30[i] = 0; f40[i] = 0; } for (int i = 0; i < 3; i++) { f10[i] = K; }'}
import struct as _s
for n,h in (('1',A1),('2',A2),('3',A3)):
 for k,l in LP.items():
  for p in ('Ar<int>','Ar<Op>','Ap<int>'):
   for q in ('Ar<int>','Ar<float>','Ap<int>'):
    both('00b0d3e8','00b0d4c4',n+k+p+q,B8+AR3+h+'struct Cv : B0 { float f10[4]; int f20[4], f30[4], f40[4]; %s a50; %s a5c; Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%(p,q,l.replace('K','1.0f')),'Cv')
Vd='template <class T> struct Vd { T* d; u32 n; Vd() : d(0), n(0) {} ~Vd() { @ } };\n'
for k,b in {'0':'if (d) fn_00b2e380(d, n * sizeof(T)); d = 0; n = 0;','1':'if (d) fn_00b2e380(d, n * sizeof(T)); n = 0; d = 0;','2':'clr(); } void clr() { if (d) fn_00b2e380(d, n * sizeof(T)); d = 0; n = 0;'}.items():
  for j,e in enumerate(('struct E8 { int a, b; };\n',)):
   for g in ('int','u32','void*'):
    for m,dd in enumerate(('Vd<E8> a4[2];','Vd<E8> a4, ac;')):
     A_('00b31514',k+g+str(m),B8+e+Vd.replace('@',b)+'extern "C" { int fn_01059308(int); int fn_01059408(int); int fn_00bcdc40(int); }\nstruct Tx { %s h; %s ~Tx(); };\nTx::~Tx() { fn_01059308((int)h); fn_01059408((int)h); fn_00bcdc40((int)h); }\n// as ._ZN2TxD1Ev 00b31514\n'%(g,dd))
if __name__=='__main__': main()
