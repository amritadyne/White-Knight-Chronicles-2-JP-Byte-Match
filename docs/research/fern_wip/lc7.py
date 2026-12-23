import lc6; from lc6 import *
F.clear()
EE={'a':'struct E4 { int a, b, c, d; E4() : a(0), b(0), c(0), d(0) {} };\n','b':'struct E4 { int a, b, c, d; E4() { d = 0; c = 0; b = 0; a = 0; } };\n','c':'struct E4 { P3 x, y; E4() {} };\n','d':'struct E4 { int a, b, c, d; void z() { d = 0; c = 0; b = 0; a = 0; } E4() { z(); } };\n'}
for k,e in EE.items():
  for n,(m,i,y) in enumerate((('int f24; E4 e; int f38;','','f38 = 0; f24 = 0;'),('int f24; E4 e; int f38;','','f24 = 0; f38 = 0;'),('int f24; E4 e; int f38;',' : f24(0), f38(0)',''),('int f24; E4 e; int f38;',' : f24(0)','f38 = 0;'),('int f24, f28; P3 f2c; int f34, f38;','','f38 = 0; f34 = 0; f28 = 0; f24 = 0;'),('P3 f24; P3 f2c; P3 f34;','',''),('int f24, f28, f2c; E3a f30;','','f28 = 0; f2c = 0; f24 = 0;'),('int f24; P3 f28, f30; int f38;','','f38 = 0; f24 = 0;'),('int f24; P3 f28, f30; int f38;','','f24 = 0; f38 = 0;'))):
    m=m.replace('E3a f30','Ar<int> f30')
    both('00b23d9c','00b23e40',k+str(n),B8+AR3+BB+e+'struct Cv : B0 { %s Cv(); virtual ~Cv(); };\nCv::Cv()%s { %s }\n'%(m,i,y),'Cv')
AC={'0':'Ax() : cap(0), n(0), d(0) {}','1':'Ax() { cap = 0; n = 0; d = 0; }','2':'Ax() { d = 0; n = 0; cap = 0; }','3':'Ax() : cap(0), n(0) { d = 0; }','4':'Ax() : d(0) { cap = 0; n = 0; }'}
for a in AC:
 for a2 in AC:
  for y in ('f24 = 0; f28 = 1; f8 = 0;','f8 = 0; f24 = 0; f28 = 1;','f24 = 0; f8 = 0; f28 = 1;'):
    both('00b6b4b4','00b6b540',a+a2+y[:3]+y[9:11],B8+AR3+'template <class T, int K> struct Ax { u32 cap, n; T* d; Ax(); ~Ax(); };\nstruct X1 { u32 cap, n; int* d; %s ~X1(); };\nstruct X2 { u32 cap, n; float* d; %s ~X2(); };\n'%(AC[a].replace('Ax','X1'),AC[a2].replace('Ax','X2'))+'struct B0 : stub_C { int f8; X1 ac; X2 a18; B0() {} virtual ~B0(); };\nstruct Cv : B0 { int f24; bool f28; P3 a2c; Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%y,'Cv')
if __name__=='__main__': main()
