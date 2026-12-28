from m5b import *
print('-----')
M='struct M%d { char c[%d]; ~M%d() __asm__("%s"); };\n'
Z='extern "C" void fn_000bf800(void*);\nextern void* g_vt[];\nstruct Zv { void** vt; ~Zv() __asm__("fn_000bf80c"); };\nstruct Z : Zv { ~Z() { vt = g_vt; fn_000bf800(this); } };\n'
s=M%(1,12,1,'fn_005cd1e8')+M%(2,204,2,'fn_000cda8c')+M%(3,96,3,'fn_0002e4bc')+M%(4,20,4,'fn_005cd17c')
P1=['char p0[324];','int p0[81];','u32 p0[81];','char p0[320]; u32 q0;','float p0[81];','double x_;  char p0[320];']
AR=['M1 a[3];','struct A3 { M1 a[3]; } a;','struct A3 { M1 a[3]; ~A3() { } } a;','struct A1 { M1 m; ~A1() { } } a[3];','struct A1 { M1 m; } a[3];','struct A1 : M1 { } a[3];','M1 a[1][3];','struct A3 { M1 a[3]; char z[24]; } a; /*','M1 a[3] __attribute__((aligned(8)));','struct A3 { struct E1 : M1 { ~E1() { } } a[3]; } a;']
ts=[]
for z in ('Z','Zq'):
  for p,a in itertools.product(P1,AR):
    q=' char p1[24]; ' if '/*' not in a else ' char p1[24]; */ '
    zz=s if z=='Z' else s+'struct Zq : Z { char q[324]; };\n'
    if z=='Zq' and p!=P1[0]: continue
    ts.append(Z+zz+'struct T : %s { %s %s%sM2 b; M3 c; M4 d, e; };'%(z,p if z=='Z' else '',a,q))
    if p==P1[0]: ts.append(ts[-1].replace('char c[12]; ~M1','u32 a, b, c; ~M1')); ts.append(ts[-2].replace('struct T : %s { '%z,'struct T : %s { ~T() { } '%z)); ts.append(Z+zz+'struct Tm { %s%sM2 b; M3 c; M4 d, e; };\nstruct T : %s { %s Tm m; };'%(a,q,z,p if z=='Z' else ''))
Q('00c26de0',ts,D=40)
