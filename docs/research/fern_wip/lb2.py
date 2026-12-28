from hv1 import *; from pm import PM2 as A; import itertools,random
s=A+'''MSK
struct Qv : W { inline void rd(const Qv& r_, const W& v) { RD } inline void qm(const Qv& a_, const Qv& b_) { QM } };
struct Qs { W t; Qv r; W s; inline void mu(const Qs& a, const Qs& b) { MU } };
struct Sk { u32 z; const s16* m_4; u32 y[2]; int m_16; };
struct Po { const Sk* m_0; const Qs* m_4; u32 z[2]; Qs* m_16; u32 y[2]; u32* m_28; u32 x[2]; hkBool m_40; inline void sy() const; const Qs*& s(); };
inline void Po::sy() const { if (!m_40) { const int n = m_0->m_16; for (int i = 0; i < n; i++) { if (m_28[i] & 2) { const Qs& l = m_4[i]; const s16 p = m_0->m_4[i]; if (p != -1) { MM } else { m_16[i] = l; } m_28[i] &= ~2; } } ((hkBool&)m_40).m_bool = 1; } }
const Qs*& Po::s() { sy(); return *(const Qs**)&m_16; }
// as ._ZN2Po1sEv 00f77f78
'''
init('00f77f78',s.replace('MSK','').replace('RD','').replace('QM','').replace('MU','').replace('MM','')); J=[]
MSK=['static inline V4 mh_() { const V4 z = {-0.5f,-0.5f,-0.5f,-0.5f}; return z; } ','extern const V4 mhx_ __asm__("lbl_0120e240"); static inline V4 mh_() { return mhx_; } ','extern const float mhx_[4] __asm__("lbl_0120e240"); static inline V4 mh_() { return *(const V4*)mhx_; } ']
K=['extern const u32 kq_[4] __asm__("lbl_01228620"); static inline vector unsigned int kq() { return *(const vector unsigned int*)kq_; }','extern const vector unsigned int kq_ __asm__("lbl_01228620"); static inline vector unsigned int kq() { return kq_; }','static inline vector unsigned int kq() { const vector unsigned int z = {0,0,0,0xffffffffu}; return z; }']
RD={}
DD='const V4 d = vec_splat(hd(%s), 0); '; 
for dv in ('r_, v','v, r_'):
  for o in itertools.permutations(range(3)):
    P=[DD%dv,'W c; c.crs(r_, v); ','const V4 w = vec_splat(r_.q, 3); ']
    b=''.join(P[k] for k in o)
    RD[dv,o,0]=b+'V4 x = vec_madd(v.q, vec_madd(w, w, mh_()), ZERO()); x = vec_madd(d, r_.q, x); x = vec_madd(w, c.q, x); q = vec_add(x, x); '
    RD[dv,o,1]=b+'W x; muls(x, v, vec_madd(w, w, mh_())); x.q = vec_madd(d, r_.q, x.q); x.q = vec_madd(w, c.q, x.q); add(x, x); '
QM={}
for dv in ('a_, b_','b_, a_'):
  for o in ('dc','cd'):
    b={'d':'const V4 d = vec_splat(hd(%s), 0); '%dv,'c':'W c; c.crs(a_, b_); '}
    pre=b[o[0]]+b[o[1]]
    QM[dv,o,0]=pre+'V4 x = vec_madd(b_.q, vec_splat(a_.q, 3), c.q); x = vec_madd(a_.q, vec_splat(b_.q, 3), x); const V4 y = vec_sub(vec_madd(a_.q, b_.q, ZERO()), d); q = vec_sel(x, y, kq()); '
    QM[dv,o,1]=pre+'const V4 wa = vec_splat(a_.q, 3), wb = vec_splat(b_.q, 3); const V4 y = vec_sub(vec_madd(a_.q, b_.q, ZERO()), d); V4 x = vec_madd(b_.q, wa, c.q); x = vec_madd(a_.q, wb, x); q = vec_sel(x, y, kq()); '
QM['m',0,0]='const V4 m = vec_madd(a_.q, b_.q, ZERO()); W c; c.crs(a_, b_); V4 x = vec_madd(b_.q, vec_splat(a_.q, 3), c.q); x = vec_madd(a_.q, vec_splat(b_.q, 3), x); q = vec_sel(x, vec_sub(m, vec_splat(hsum(m), 0)), kq()); '
MU=['Qv x; x.rd(a.r, b.t); t.add(a.t, x); r.qm(a.r, b.r); s.mul4(a.s, b.s); ','W z; z.mul4(a.s, b.s); Qv x; x.rd(a.r, b.t); t.add(a.t, x); r.qm(a.r, b.r); s = z; ','const V4 z = vec_madd(a.s.q, b.s.q, ZERO()); Qv x; x.rd(a.r, b.t); t.add(a.t, x); r.qm(a.r, b.r); s.q = z; ','Qv x; x.rd(a.r, b.t); W z; z.mul4(a.s, b.s); t.add(a.t, x); r.qm(a.r, b.r); s = z; ','Qv x; x.rd(a.r, b.t); x.add(x, a.t); t = x; r.qm(a.r, b.r); s.mul4(a.s, b.s); ']
MM=['m_16[i].mu(m_16[p], l);','const Qs& q = m_16[p]; m_16[i].mu(q, l);','Qs& o = m_16[i]; o.mu(m_16[p], l);']
X=list(itertools.product(range(3),range(3),RD,QM,range(5),range(3))); random.seed(int(sys.argv[1])); random.shuffle(X)
def mk(x): return s.replace('MSK',MSK[x[0]]+K[x[1]]).replace('RD',RD[x[2]]).replace('QM',QM[x[3]]).replace('MU',MU[x[4]]).replace('MM',MM[x[5]])
R=ev([(mk(x),x) for x in X[:250]],out='hp/lb2',top=2)
OP=[range(3),range(3),list(RD),list(QM),range(5),range(3)]; best=min(range(len(R)),key=lambda i:(R[i][0]+R[i][1])); cur=X[best]; sc=R[best][0]+R[best][1]
for rnd in range(3):
  N=[cur[:i]+(v,)+cur[i+1:] for i in range(6) for v in OP[i] if v!=cur[i]]
  R=ev([(mk(x),x) for x in N],out='hp/lb2b',top=0); b=min(range(len(R)),key=lambda i:(R[i][0]+R[i][1]))
  if R[b][0]+R[b][1]>=sc: break
  cur=N[b]; sc=R[b][0]+R[b][1]; print(R[b][:2],cur)
open(S+'/hp/lb2c.cpp','w').write(mk(cur)); print(cur,sc); raw(mk(cur),n=0,m=60)
