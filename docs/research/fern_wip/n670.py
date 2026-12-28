"money_get::do_get: 01053d58 (string), 01054074 (double), wide 01037248, 01037570"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run; from sh import shape
import hv
q=open('build/try/sg_0104e08c.cpp').read(); w=open('build/try/sg_0102f0a0.cpp').read()
IT={'char':q[q.index('struct Sb_'):q.index('union Uo_')].replace('_0104e08c','_A'),'u16':w[w.index('struct Sb_'):w.index('union Uo_')].replace('_0102f0a0','_A')}
EQ='''  bool eq(const Ii_A& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
'''
T='''#include "wkc2.h"
@O#include "wkc2_xstring.h"
typedef @E E;
@I
@X
struct Mg_A { void* v; u32 r; void* cv;
  Bs<E> getm(Ii_A& f, Ii_A& l, bool i, void* io) const __asm__("fn_@P");
  Ii_A do_get(Ii_A f, Ii_A l, bool i, void* io, int* st, @V v) const; };
Ii_A Mg_A::do_get(Ii_A f, Ii_A l, bool i, void* io, int* st, @V v) const {
  @B
}
// as .@S A
'''
OPT0='#define XS_MY2\n#define XS_CPYT\n#define XS_TIDY_CALL\n'
def mk(a,E,P,V,B,h=None,o=OPT0,X=''):
  sy='_ZNK11Mg_%s6do_getE11Ii_%sS0_bPvPi%s'%(a,a,'Rd' if 'double' in V else 'R2BsI%sE'%('c' if E=='char' else 't'))
  it=IT[E]; i=it.index('  Ii_A& operator++'); it=it[:i]+EQ+it[i:]
  t=T.replace('@O',o).replace('@E',E).replace('@P',P).replace('@V',V).replace('@B',B).replace('@S',sy).replace('@I',it).replace('@X',X)
  t=re.sub(r'(?<=[a-z])_A\b','_'+a,t).replace('// as .%s A'%sy,'// as .%s %s'%(sy,a))
  return (t.replace(hv.inc,h) if h else t),sy
CC='  Bs(const Bs& s) { tidy(); assign(s, 0, (u32)-1); }'
HB=hv.H.replace(CC,'  Bs& operator=(const Bs& s) { if (this != &s) assigni(s, 0, (u32)-1); return *this; }\n'+CC)
BB={'0':'Bs<E> s = getm(f, l, i, io); if (f.eq(l)) *st |= 1; if (s.size() == 0) *st |= 2; else v = s; return f;','1':'Bs<E> s = getm(f, l, i, io); if (f.eq(l)) *st |= 1; if (s.size() != 0) v = s; else *st |= 2; return f;','2':'Bs<E> s = getm(f, l, i, io); if (f.eq(l)) *st |= 1; if (s.size() == 0) *st |= 2; else v.assigni(s, 0, (u32)-1); return f;'}
if __name__=='__main__':
 for a,E,P in (('01053d58','char','01051358'),('01037248','u16','01034b60')):
  J=[]
  for b,bb in BB.items():
    for on,o in {'':OPT0,'n':OPT0.replace('#define XS_TIDY_CALL\n','')}.items():
      t,sy=mk(a,E,P,'Bs<E>&',bb,h=HB,o=o); J.append((t,b+on))
  r=shape(a,sy,J,['-O2']); print(a,[x[:2] for x in r],run(a,sy,J,['-O2'])[:2]); open(S+'/mg_%s.cpp'%a,'w').write(J[r[0][2]][0]); open(S+'/mg_%s.sy'%a,'w').write(sy)
