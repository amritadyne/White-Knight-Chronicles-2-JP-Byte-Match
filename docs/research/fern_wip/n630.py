"money_put family: narrow string 01055770, wide double 01042770, wide string 0103fdec"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run; from sh import shape
import hv
AS='''  Bs& assign(const E* q, u32 n) {
    if (inside(q)) return assign(*this, q - my(), n);'''
assert AS in hv.H
H2=hv.H.replace(AS,AS.replace('Bs& assign(','Bs& assignz(').replace('return assign(*this','return assigni(*this')+'\n    if (grow(n)) { T::cpy(my(), q, n); eos(n); }\n    return *this;\n  }\n  Bs(const E* q, u32 n) { tidy(); assignz(q, n); }\n'+AS)
T='''#include "wkc2.h"
@O#include "wkc2_xstring.h"
typedef @E E;
extern "C" int spf_A(char* b, const char* f, ...) throw() __asm__("fn_00b98e08");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_A(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, cv); return w; }
struct Oi_A { bool f; void* b; };
struct Mp_A { void* v; u32 r; void* cv;
  Oi_A putm(Oi_A d, bool i, void* io, E fill, bool neg, Bs<E> s) const __asm__("fn_@P");
  Oi_A do_put(Oi_A d, bool i, void* io, E fill, @V) const; };
Oi_A Mp_A::do_put(Oi_A d, bool i, void* io, E fill, @V) const {
  @B
}
// as .@S A
'''
OPT0='#define XS_MY2\n#define XS_CPYT\n#define XS_TIDY_CALL\n'
def mk(a,E,P,V,B,h=None,o=OPT0):
  sy='_ZNK11Mp_%s6do_putE11Oi_%sbPv%s%s'%(a,a,'c' if E=='char' else 't','d' if 'double' in V else 'RK2BsI%sE'%('c' if E=='char' else 't'))
  t=T.replace('@O',o).replace('@E',E).replace('@P',P).replace('@V',V).replace('@B',B).replace('@S',sy)
  t=re.sub(r'(?<=[a-z])_A\b','_'+a,t).replace('// as .%s A'%sy,'// as .%s %s'%(sy,a))
  return t.replace(hv.inc,h or H2),sy
JD=[]; 
D='bool neg = false; if (v < 0) neg = true, v = -v; u32 x; for (x = 0; 1e35 <= v && x < 5000; x += 10) v /= 1e10; '
for n,b in {'0':'Bs<E> s; char b[40]; int n = spf_A(b, "%.0Lf", v);','1':'char b[40]; Bs<E> s; int n = spf_A(b, "%.0Lf", v);'}.items():
  for k,e in {'0':' for (int k = 0; k < n; ++k) s.appendi(1, mk(b[k], cv)); s.appendi(x, mk(\'0\', cv));','1':' for (int k = 0; k < n; ++k) { E w = mk(b[k], cv); s.appendi(1, w); } E z = mk(\'0\', cv); s.appendi(x, z);'}.items():
    JD.append((mk('01042770','u16','01037b64','double v',D+b+e+' return putm(d, i, io, fill, neg, s);'),n+k))
JS=[];JW=[]
LP={'0':'for (n = 0; Z <= p[n] && p[n] <= Q; ++n) ;','1':'for (n = 0; p[n] >= Z && p[n] <= Q; ++n) ;','2':'for (n = 0; Z <= p[n] && p[n] <= Q; ) ++n;','3':'for (const E* q = p; Z <= *q && *q <= Q; ++q) ++n;'}
PT={'0':'const E* p = v.my(); if (*p == M) neg = true, ++p;','1':'const E* p = v.my(); if (*p == M) { neg = true; ++p; }','2':'const E* p = v.my(); if (*p != M) neg = false; else neg = true, ++p;','3':'const E* p = v.my(); if (*p != M) neg = false; else { ++p; neg = true; }'}
for l,ll in LP.items():
  for p,pp in PT.items():
    for c,cc in {'0':'Bs<E> s(p, n);','1':'Bs<E> s; s.assignz(p, n);'}.items():
      for ap in ('appendi(1, ','append(1, '):
        nd='bool neg;' if p in '23' else 'bool neg = false;'
        nn='u32 n = 0; ' if l=='3' else 'u32 n; '
        body=nd+' '+pp+' '+nn+ll+' '+cc+' if (n == 0) s.'+ap+'Z); return putm(d, i, io, fill, neg, s);'
        JS.append((mk('01055770','char','0104f854','const Bs<E>& v',re.sub(r'\bZ\b',"'0'",re.sub(r'\bQ\b',"'9'",re.sub(r'\bM\b',"'-'",body)))),l+p+c+ap[6]))
        for q,qq in {'0':"Z + 9",'1':'(E)(Z + 9)'}.items():
         for zz in ('E','const E'):
          JW.append((mk('0103fdec','u16','01037b64','const Bs<E>& v',zz+" Z = mk('0', cv); "+re.sub(r'\bQ\b',qq,re.sub(r'\bM\b',"mk('-', cv)",body))),l+p+c+ap[6]+q+zz[0]))
if __name__=='__main__':
  for a,JJ in (('01042770',JD),('01055770',JS),('0103fdec',JW)):
    sy=JJ[0][0][1]; J=[(x[0],n) for x,n in JJ]
    r=shape(a,sy,J,['-O2']); print(a,[x[:2] for x in r][:8],str(r[-1])[:200]); print(run(a,sy,[J[x[2]] for x in r[:30]],['-O2'])[:2]); open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0]); open(S+'/mp_%s.sy'%a,'w').write(sy)
