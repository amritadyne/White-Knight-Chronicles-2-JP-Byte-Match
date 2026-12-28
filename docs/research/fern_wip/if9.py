import sys,io; _o=sys.stdout; sys.stdout=io.StringIO()
exec(open(S+'/if8.py').read().split('V={}')[0]) if 0 else None
import os; S=os.environ['S']; exec(open(S+'/if8.py').read().split('V={}')[0]); sys.stdout=_o
import gmk,itertools
AI='__attribute__((always_inline)) '
PK='Az<Fv> P(n); Az<float> K(n);'
G='fit(n - 1, P, K, 0, p, tol, nn, U, Q);'
dc='Az() : d(0)'; cc='Az(const Az& o) :'; ck='Az(int k) {'; dt='~Az() {'; oe='Az& operator=(const Az& o) {'
for q in (dc,cc,ck,dt,oe): assert b.count(q)==1,q
oa=b.index(oe); body=b[oa+len(oe):b.index('return *this; }',oa)]
CC=[('Az(const Az& o) : d(0), n(0), c(0x80000000) { *this = o; }','std'),('Az(const Az& o) : d(0), n(0), c(0x80000000) { %s}'%body.replace('return *this','return'),'own'),('Az(const Az& o) : d(0), n(0), c(0x80000000) { as_(o.d, o.n); } void as_(const T* o_, int m) { if (cap() < m) { if (c >= 0) TM->de(d, cap() * sizeof(T), 24); d = (T*)TM->al(m * sizeof(T), 24); c = m | (c & 0x40000000); } n = m; cpy(d, o_, m); }','as')]
cur=[x for x,_ in CC if x in b][0]
i1=mid.index('for (int i'); 
fl=mid.replace('const float* v_ = (const float*)pts;','')
W={ '0':('',PK+mid+'Az<Fv> Q; Az<float> U; int nn; '+G+tail),
 'fill':('static inline void fl_(int n, const float* par, const Fv* pts, Az<Fv>& P, Az<float>& K) { %s }\n'%fl,PK+' fl_(n, par, pts, P, K); Az<Fv> Q; Az<float> U; int nn; '+G+tail),
 'out':('static inline void ou_(int p, int nn, int* nk, float* kn, int* nc, Fv* ct, Az<Fv>& Q, Az<float>& U) { %s }\n'%tail,PK+mid+'Az<Fv> Q; Az<float> U; int nn; '+G+' ou_(p, nn, nk, kn, nc, ct, Q, U);'),
 'rest':('static inline void rs_(int n, const Az<Fv>& P, const Az<float>& K, int p, float tol, int* nk, float* kn, int* nc, Fv* ct) { Az<Fv> Q; Az<float> U; int nn; %s %s }\n'%(G,tail),PK+mid+' rs_(n, P, K, p, tol, nk, kn, nc, ct);'),
 'restm':('static inline void rs_(int m, const Az<Fv>& P, const Az<float>& K, int p, float tol, int* nk, float* kn, int* nc, Fv* ct) { Az<Fv> Q; Az<float> U; int nn; %s %s }\n'%(G.replace('n - 1','m'),tail),PK+mid+' rs_(n - 1, P, K, p, tol, nk, kn, nc, ct);')}
J=[]
fp='Az<float> K, int z'
for wn,(pre,bd) in W.items():
  for ci,(ct_,cn) in enumerate(CC):
    for mask in range(32):
      x=b.replace(cur,ct_)
      for bit,q in enumerate((dc,cc,ck,dt,oe)):
        if mask>>bit&1: x=x.replace(q,AI+q)
      J.append((x[:x.index('void wfit(')]+pre+head+bd+' }\n'+x[x.index('// as .'):],(wn,cn,mask)))
R=ev(J,out='hp/if9',top=6); s=open(S+'/hp/if9.cpp').read(); print([l for l in O_(s) if re.match(r'addi r(4|5|0|9|10),r1',l)])
