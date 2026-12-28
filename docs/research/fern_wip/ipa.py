import os; S=os.environ['S']
exec(open(S+'/ip9.py').read().split('V=[]')[0])
rw=re.search(r'static inline int rw\(int n\) \{.*?\n',b).group(0) if re.search(r'static inline int rw\(int n\) \{.*?\n',b) else ''; rw=re.search(r'static inline int rw\(int n\) \{[^}]*\}',b).group(0)
def RW(k): return 'static inline int rw(int n) { %sif (n <= 24) return 2; return 11; }'%''.join('if (n == %d) return %d; '%(1000+i,20+i) for i in range(k))
J=[]
for k in range(4,40,3):
  for u in (2,3,4,5,7):
    for m in (0,1):
      J.append((b.replace(rw,RW(k)).replace(U0,' '.join('struct U%d : T { ~U%d(); }; U%d::~U%d() {}'%((j,)*4) for j in range(u))+(' void mk_(void* p) { ((T*)p)->~T(); }' if m else '')),(k,u,m)))
def f(j):
  r=[]
  for y in ('_ZN1TD1Ev','_ZN1TD2Ev'):
    try: O=comp(y,j[0],gmk.FL); r.append((cnt(gmk.TG,O),len(O)))
    except Exception: r.append((9999,0))
  return (r[1],r[0],j[1])
with ThreadPoolExecutor(4) as p: R=sorted(p.map(f,J))
for r in R[:6]: print(r)
D=dict((n,x) for x,n in J); open(S+'/hp/ipa.cpp','w').write(D[R[0][2]])
