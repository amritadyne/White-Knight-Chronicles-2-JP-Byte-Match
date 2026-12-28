from hv1 import *; import gmk
s=open(S+'/hp/ipa.cpp').read().replace('// as ._ZN1TD1Ev 00f38c28','// as ._ZN1TD2Ev 00f39048'); init('00f39048',s)
r0=re.search(r'static inline int rw\(int n\) \{[^}]*\}',s).group(0)
def RW(k): return 'static inline int rw(int n) { %sif (n <= 24) return 2; return 11; }'%''.join('if (n == %d) return %d; '%(1000+i,20+i) for i in range(k))
u=s[s.index('struct U0'):s.index('// as')]
J=[]
for k in range(0,40,2):
  for n,w in enumerate(['struct U : T { ~U(); }; U::~U() {} ','struct U : T { ~U(); }; U::~U() {} void mk_(void* p) { ((T*)p)->~T(); } ','struct U { T t; ~U(); }; U::~U() {} ']):
    for y in ('_ZN1UD2Ev','_ZN1UD1Ev','_Z3mk_Pv','_ZN1TD2Ev','_ZN1TD1Ev'): J.append((s.replace(r0,RW(k)).replace(u,w),y,(k,n,y)))
def f(j):
  try: O=comp(j[1],j[0],gmk.FL); return (cnt(gmk.TG,O),len(O),j[2])
  except Exception: return (9999,0,j[2])
with ThreadPoolExecutor(4) as p: R=sorted(p.map(f,J))
for r in R[:14]: print(r)
D=dict((n,x) for x,y,n in J); open(S+'/hp/ipd.cpp','w').write(D[R[0][2]])
