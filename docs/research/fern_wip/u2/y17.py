exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
H='typedef long long s64; struct Mk { u16 a, b, c; }; extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
O=[]
A,Bb,C='*q0','(*q1 << 16)','((s64)*q2 << 32)'
ors=[]
for p in itertools.permutations((A,Bb,C)):
  ors.append(' | '.join(('(s64)' if i==0 and x==A else '')+x for i,x in enumerate(p)))
  ors.append('(%s | %s) | %s'%(p[0],p[1],p[2]))
g1='u16 *q1 = &p->b, *q2 = &p->c; '
for x in ors:
 for w in ('%s | (1LL << n)','(1LL << n) | %s','(%s) | (1LL << n)'):
  y=(w%x)
  for st in ('p->a = m; *q1 = m >> 16; *q2 = m >> 32;',):
   core=g1+'s64 m = '+y.replace('*q0','p->a')+'; '+st
   O.append((H,'if ((u32)(n - 6) <= 31) { fn_00a92520(); %s fn_00a91634(); }'%core))
   O.append((H+'static inline void sm(Mk* p, int n) { %s }\n'%core,'if ((u32)(n - 6) <= 31) { fn_00a92520(); sm(p, n); fn_00a91634(); }'))
s=['#include "wkc2.h"\n'+h+'void f(Mk* p, int n) { '+b+' }\n// as ._Z1fP2Mki 00aa6dcc\n' for h,b in O]
sc,D=bat.score('00aa6dcc',s); print(sc); i=sc.index(min(sc)); print(s[i]); bat.show('00aa6dcc',D[i],1500)
