from hv1 import *; import itertools
b=open(S+'/hp/if5.cpp').read(); init('00fb5628',b)
i=b.index('void wfit('); j=b.index('// as .'); fn=b[i:j]
k=fn.index('Az<Fv> P(n); Az<float> K(n);'); l=fn.index('Az<Fv> Q;'); m=fn.index('*nc = nn + 1;'); mid=fn[k+len('Az<Fv> P(n); Az<float> K(n);'):l]; tail=fn[m:fn.rindex('}')]; head=fn[:k]
r=b.replace('Az<float> K, int z','Az<float>& K, int z')
def mk(x,body): return x[:x.index('void wfit(')]+head+body+' }\n'+x[x.index('// as .'):]
V={}
PK='Az<Fv> P(n); Az<float> K(n);'
G='fit(n - 1, P, %s, 0, p, tol, nn, U, Q);'
V['base']=(b,PK+mid+'Az<Fv> Q; Az<float> U; int nn; '+G%'K'+tail)
for st in ('Az<float> T_(K); ','Az<float> T_; T_ = K; ','const Az<float>& T_ = Az<float>(K); ','Az<float> T_ = Az<float>(K); '):
  if 'const' in st: rr=b.replace('Az<float> K, int z','const Az<float>& K, int z')
  else: rr=r
  V['in '+st]=(rr,PK+mid+'Az<Fv> Q; Az<float> U; int nn; { '+st+G%'T_'+'} '+tail)
  V['in2 '+st]=(rr,PK+mid+'{ Az<Fv> Q; Az<float> U; int nn; { '+st+G%'T_'+'} '+tail+' }')
  V['fl '+st]=(rr,PK+mid+st+'Az<Fv> Q; Az<float> U; int nn; '+G%'T_'+tail)
  V['fl2 '+st]=(rr,PK+mid+'Az<Fv> Q; Az<float> U; int nn; '+st+G%'T_'+tail)
w='static inline void wf(int m, const Az<Fv>& P, %s K, int p, float tol, int& nn, Az<float>& U, Az<Fv>& Q) { fit(m, P, K, 0, p, tol, nn, U, Q); }\nvoid wfit('
for q in ('const Az<float>&','Az<float>'):
  V['w '+q]=(b.replace('void wfit(',w%q),PK+mid+'Az<Fv> Q; Az<float> U; int nn; wf(n - 1, P, K, p, tol, nn, U, Q);'+tail)
V['w2']=(r.replace('void wfit(',w%'Az<float>'),V['w Az<float>'][1])
import re; import gmk
for n,(x,bd) in V.items():
  s=mk(x,bd)
  try: O=O_(s)
  except Exception: print(n,'ERR'); continue
  q=[l for l in O if re.match(r'addi r(4|5|0|9|10),r1',l)][:5]; print(n,cnt(gmk.NT,nz(O)),cnt(gmk.TG,O),q)
print([l for l in gmk.TG if re.match(r'addi r(4|5|0|9|10),r1',l)])
