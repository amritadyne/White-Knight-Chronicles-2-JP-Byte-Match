import h7,h1; from h7 import *
import fam, itertools
flags(['-O3'])
CL='n = 0; d = 0; cap = 0;'
ks=['int a; float b, c, d;','int a; float b[3];','int a; float b, c, d; K(const K& o) : a(o.a), b(o.b), c(o.c), d(o.d) {}','Op_ a; float b, c, d;','int a; V3 b;']
V=[]
for i,k in enumerate(ks):
  for o,b in enumerate((i0[0],i0[2])):
    for c in itertools.permutations(('n = 0;','d = 0;','cap = 0;')):
      for lp in ('new (&q[i]) T(o.d[i]);','new (&q[i]) T(o[i]);'):
        s=W+PL2+OPD+'struct V3 { float x, y, z; };\nstruct Op_ { int p; Op_(const Op_& o) : p(o.p) {} };\n'+(OE%b).replace('new (&q[i]) T(o.d[i]);',lp)+AT%k+'\n// as ._ZN2ArI1KEaSERKS1_ 00c60398\n'
        s=s.replace('T& operator[](int i) { return d[i]; } };\ntemplate <class T> struct Pn','T& operator[](int i) const { return d[i]; } };\ntemplate <class T> struct Pn')
        assert CL in s
        V.append(('%d%d%s%s'%(i,o,'o' if 'o[i]' in lp else '',''.join(x[0] for x in c)),s.replace(CL,' '.join(c),1)))
go('00c60398',V,6,30)
x='00aef484'; a=h7.F[x][0][1]
D='Op c, d; bool e;'; I='T::T() : e(1)'
V=[]
for n,(d,i) in enumerate((('Op c[2]; bool e;',I),(D,'T::T() : c(0), d(0), e(1)'),('Op d; Op c; bool e;',I),('Op c, d; bool e;','T::T() : c(), d(), e(true)'),('bool ee; Op c, d; bool e;',I))):
    V.append((str(n),a.replace(D,d).replace(I,i)))
V.append(('w',a.replace('Op() : p(0) {}','Op() { p = 0; }')))
V.append(('L',a.replace('L1() : h(0) {} virtual','L1() { h = 0; } virtual')))
V.append(('Z',a.replace('struct T : L1 { Op c, d; bool e;','struct Qq { Op a; Op b; bool e; Qq() : e(true) {} };\nstruct T : L1 { Qq q;').replace(I,'T::T()')))
V.append(('Z2',a.replace('struct T : L1 { Op c, d; bool e;','struct Qq { Op a; Op b; bool e; Qq(bool k) : e(k) {} };\nstruct T : L1 { Qq q;').replace(I,'T::T() : q(true)')))
V.append(('Y',a.replace('H(T* q) : t(q) {}','H(T* q) { t = q; }')))
V.append(('X',a.replace(I+' { h','T::T() { e = true; h')))
V.append(('X2',a.replace(I,'T::T()').replace('new H(this);','new H(this); e = true;')))
go(x,V,20,30)
