from hv1 import *; from oclimb import *; import gmk,itertools,random
s=open(S+'/best/00ca0ad0.cpp').read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init('00ca0ad0',s)
D='char bs[512]; int k; int h; const char* s; int len; int rem; int hr; char* b;'; I='k = 512; h = 512 / es; s = (const char*)d; len = es * n; rem = len % 512; hr = rem / es; b = bs;'
J=[]; L=D[:-1].split('; ')
random.seed(1); P=list(itertools.permutations(L[1:])); random.shuffle(P)
for p in P[:250]: J.append((s.replace(D,'char bs[512]; '+'; '.join(p)+';'),p))
for p in P[:20]: J.append((s.replace(D,'; '.join(p)+'; char bs[512];'),p))
# declared at initialization
def ini(o): return ' '.join({'k':'int k = 512;','h':'int h = 512 / es;','s':'const char* s = (const char*)d;','len':'int len = es * n;','rem':'const int rem = len % 512;','hr':'const int hr = rem / es;','b':'char* const b = bs;'}[x] for x in o)
O=[o for o in itertools.permutations(['k','h','s','len','rem','hr','b']) if o.index('len')<o.index('rem')<o.index('hr')]; random.shuffle(O)
for o in O[:250]: J.append((s.replace(D+' '+I,'char bs[512]; '+ini(o)),o))
R=ev(J,out='hp/jq2',top=4); o=sorted(R,key=lambda r:(r[1],r[0])); print(o[:4])
