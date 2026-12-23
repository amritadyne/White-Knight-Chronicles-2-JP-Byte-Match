import lc7; from lc7 import *
F.clear()
P3S={'0':'P3 a2c;','1':'P4 a2c;','2':'P5 a2c;'}
for e in ('{}',';'):
 for pp,ps in P3S.items():
  for b in ('bool','u8','int:8'):
   for y in list(itertools.permutations(('f24 = 0;','f28 = 1;','f8 = 0;')))+[('@: f24(0), f28(1)','f8 = 0;'),('@: f24(0)','f28 = 1;','f8 = 0;'),('@: f24(0)','f8 = 0;','f28 = 1;')]:
    if b=='int:8': continue
    i=''
    if y[0][0]=='@': i=' '+y[0][1:]; y=y[1:]
    both('00b6b4b4','00b6b540',e+pp+b+i+''.join(x[:3]+x[-2] for x in y),B8+AR3+'struct P4 { int a, b; P4() { a = 0; b = 0; } }; struct P5 { int a, b; P5() { b = 0; a = 0; } };\nstruct X1 { u32 cap, n; int* d; %s ~X1(); };\nstruct X2 { u32 cap, n; float* d; %s ~X2(); };\n'%(AC['2'].replace('Ax','X1'),AC['2'].replace('Ax','X2'))+'struct B0 : stub_C { int f8; X1 ac; X2 a18; B0() {} virtual ~B0() %s };\nstruct Cv : B0 { int f24; %s f28; %s Cv(); virtual ~Cv(); };\nCv::Cv()%s { %s }\n'%(e,b,ps,i,' '.join(y)),'Cv')
if __name__=='__main__': main()
