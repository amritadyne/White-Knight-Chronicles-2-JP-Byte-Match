import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run; from sh import shape
a='01054970'; sy='_ZNK11Mp_010549706do_putE11Oi_01054970bPvcd'
T='''#include "wkc2.h"
@O#include "wkc2_xstring.h"
typedef char E;
extern "C" int spf_A(char* b, const char* f, ...) __asm__("fn_@F");
extern "C" const char fmt_A[] ;
struct Oi_A { bool f; void* b; };
struct Mp_A { void* v; u32 r; 
  Oi_A putm(Oi_A d, bool i, void* io, E fill, bool neg, Bs<E> s) const __asm__("fn_0104f854");
  Oi_A do_put(Oi_A d, bool i, void* io, E fill, double v) const; };
Oi_A Mp_A::do_put(Oi_A d, bool i, void* io, E fill, double v) const {
  @B
}
// as .@S A
'''
P1='bool neg = false; if (v < 0) neg = true, v = -v; '
LP={'0':'u32 x; for (x = 0; 1e35 <= v && x < 5000; x += 10) v /= 1e10; ','1':'u32 x = 0; for (; 1e35 <= v && x < 5000; x += 10) v /= 1e10; '}
B2={'0':'Bs<E> s; char b[40]; int n = spf_A(b, "%.0Lf", v); for (int k = 0; k < n; ++k) s.@A(1, b[k]); s.@A(x, \'0\'); return putm(d, i, io, fill, neg, s);',
'1':'char b[40]; Bs<E> s; int n = spf_A(b, "%.0Lf", v); for (int k = 0; k < n; ++k) s.@A(1, b[k]); s.@A(x, \'0\'); return putm(d, i, io, fill, neg, s);'}
import bat
def mk(l,b,ap,o,F): 
  t=T.replace('@B',P1+LP[l]+B2[b]).replace('@A',ap).replace('@O',o).replace('@F',F).replace('@S',sy).replace('// as .%s A'%sy,'// as .%s %s'%(sy,a))
  return re.sub(r'(?<=[a-z])_A\b','_'+a,t)
OO={'0':'','t':'#define XS_TIDY_CALL\n','m':'#define XS_MY2\n#define XS_TIDY_CALL\n'}
F='00b91f3c'
J=[(mk(l,b,ap,o,F),l+b+ap+on) for l in LP for b in B2 for ap in ('appendi','append') for on,o in OO.items()]
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r]); open(S+'/mp0.cpp','w').write(J[r[0][2]][0])
