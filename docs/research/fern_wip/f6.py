import f5; from f5 import *; import fam
F.clear()
for v in '1358':
    P=PB+VB[v]
    t='struct T { Bf n; %s Ar<Op> c; T(const char* s); };\nT::T(const char* s) : n(s)%s {}\n// as ._ZN1TC1EPKc @@'
    for x in ('00b22104',): F.setdefault(x,[]).append((v,W+P+(t%('','')).replace('@@',x)+'\n'))
    for x in ('00b21d38','00b22204'):
        for k,(a,b) in enumerate((('int a, b;',', a(0), b(0)'),('Pn<Rx*> a;',''),('int a, b;',', b(0), a(0)'))): F.setdefault(x,[]).append((v+str(k),W+P+(t%(a,b)).replace('@@',x)+'\n'))
    for x in ('00b24904','00b24d64'):
        for k,(a,b) in enumerate((('struct L1 : stub_C { Bf n; L1(const char* s) : n(s) {} virtual ~L1() {} };\nstruct T : L1 { u8 b; Ar<Op> c; ',''),('struct L1 : stub_C { Bf n; L1(const char* s) : n(s) {} virtual ~L1(); };\nstruct T : L1 { u8 b; Ar<Op> c; ',''))):
          for m,(i,j) in enumerate(((', b(z)',''),('','b = z;'))):
            F.setdefault(x,[]).append((v+str(k)+str(m),W+P.replace('stub_C(); virtual','stub_C(); int zz; virtual')+a+'T(const char* s, bool z); virtual ~T(); };\nT::T(const char* s, bool z) : L1(s)'+i+' {'+j+'}\n// as ._ZN1TC1EPKcb '+x+'\n'))
            F[x].append((v+str(k)+str(m)+'8',F[x][-1][1].replace('u8 b','bool b')))
# switch ctor, ref getter, scanning ones
SW='switch (k) { case 1: %s = 1; break; case 2: %s = 7; break; case 3: %s = 5; break; case 4: %s = 4; break; case 5: %s = 3; break; case 7: %s = 2; break; default: %s = 6; }'
def sw(e): return SW.replace('%s',e)
for x in ('00b54d58','00b54ec0','00b54bd0'):
    for k,(c,i) in enumerate((('int a, b;','a(z), b(y)'),('int a, b;',''))):
        for m,q in enumerate((sw('k0'),)):
            B='struct L1 : stub_C { int zz; int b, a; L1(int y, int z) : %s virtual ~L1() {} };\n'%('b(z), a(y) {}' if k==0 else 'b() { a = y; b = z; }')
            for n,D in enumerate(('struct T : L1 { Op p; int t; T(int k, Rx* q, int y, int z); virtual ~T(); };\nT::T(int k, Rx* q, int y, int z) : L1(y, z), p(q) { '+sw('t')+' }','struct L2 : L1 { Op p; L2(Rx* q, int y, int z) : L1(y, z), p(q) {} virtual ~L2() {} };\nstruct T : L2 { int t; T(int k, Rx* q, int y, int z); virtual ~T(); };\nT::T(int k, Rx* q, int y, int z) : L2(q, y, z) { '+sw('t')+' }')):
                F.setdefault(x,[]).append((str(k)+str(n),W+PF.replace('stub_C(); virtual','stub_C(); virtual')+B+D+'\n// as ._ZN1TC1EiP2Rxii '+x+'\n'))
                F[x].append((str(k)+str(n)+'z',F[x][-1][1].replace('int zz; int b, a;','int zz, b, a;').replace('int zz, b, a;','int zz; int b, a;').replace('struct stub_C { stub_C();','struct stub_C { stub_C();').replace('L1 : stub_C { int zz;','L1 : stub_C {')))
for x,o,vo in (('00aece1c',18,32),('00aed0c8',17,28)):
  for k,b in enumerate(('if (!t->h.p) { Op n(mk(g)); t->h = n; } return t->h;','if (!t->h.p) t->h = Op(mk(g)); return t->h;','if (!t->h.p) t->h = mk(g); return t->h;')):
    F.setdefault(x,[]).append((str(k),W+PF+'struct G { %s virtual Rx* mk(const char*, const char*); };\nextern "C" { extern G* gg; extern char s1[], s2[]; }\nstruct T { int z[%d]; Op h; };\n'%(' '.join('virtual void v%d();'%i for i in range(vo//4)),o)+'Op f(T* t) { '+b.replace('mk(g)','gg->mk(s1, s2)')+' }\n// as ._Z1fP1T '+x+'\n'))
if __name__=='__main__': main()
