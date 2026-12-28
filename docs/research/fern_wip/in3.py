from in1 import *; import gmk,random,itertools; random.seed(4)
b=open(S+'/hp/in2.cpp').read(); b=re.sub(r'extern "C" void stub_lcp.*?\n','',b); init('00d1c410',b); T=gmk.TG
AI='static inline __attribute__((always_inline)) '
f0=AI+'void fr(El& e) { fr_(e.p, e.m); }'; assert f0 in b
FR=[f0,AI+'void fr(El& e) { void* const q = e.p; fr_(q, e.m); }',AI+'void fr(El& e) { Pm& m = e.m; fr_(e.p, m); }',AI+'void fr(El& e) { void* q; q = e.p; Pm& m = e.m; fr_(q, m); }']
h0='void fr_(void* p, Pm& m_) { Ca c(p, &g_cls);'
HD=[h0,'void fr_(void* const p, Pm& m_) { Ca c(p, &g_cls);','void fr_(void* const& p, Pm& m_) { Ca c(p, &g_cls);','void fr_(void* p_, Pm& m_) { void* const p = p_; Ca c(p, &g_cls);','void fr_(void* p, Pm& m_) { const Ca& c = Ca(p, &g_cls);','void fr_(void* p, Pm& m_) { const hkClass* const k_ = &g_cls; Ca c(p, k_);']
HD=[h for h in HD]
L0='for (int i = 0; i < a.n; i++) { fr(a[i]); a[i].m.~Pm(); }'
LP=[L0,'for (int i = 0; i < a.n; i++) { El& e = a[i]; fr(e); a[i].m.~Pm(); }','for (int i = 0; i < a.n; i++) { fr(a[i]); Pm& m = a[i].m; m.~Pm(); }','int i = 0; for (; i < a.n; i++) { fr(a[i]); a[i].m.~Pm(); }','for (int i = 0; i < a.n; i++) { fr(a.d[i]); a.d[i].m.~Pm(); }']
W0='struct W { Ar<El> m_0; __attribute__((always_inline)) ~W() { lp_(m_0); } };'; assert W0 in b
WW=[W0,'struct W : Ar<El> { __attribute__((always_inline)) ~W() { lp_(*this); } };','struct W { Ar<El> m_0; __attribute__((always_inline)) ~W() { %s } };'%L0.replace('a.n','m_0.n').replace('a[i]','m_0[i]'),'struct W0 { Ar<El> m_0; }; struct W : W0 { __attribute__((always_inline)) ~W() { lp_(m_0); } };']
R0='R::~R() { }'
J=[]
for q in itertools.product(range(len(FR)),range(len(HD)),range(len(LP)),range(len(WW))):
  if random.random()>0.6: continue
  x=b.replace(f0,FR[q[0]]).replace(h0,HD[q[1]]).replace(L0,LP[q[2]],1).replace(W0,WW[q[3]])
  J.append((x,q))
ev(J,out='hp/in3',top=8)
def sl(O): return [int(re.search(r',(\d+)\(r1\)',l)[1]) for l in O if l.startswith('ld r') and 200<=int(re.search(r',(\d+)\(r1\)',l)[1])<=248]
s=open(S+'/hp/in3.cpp').read(); raw(s,n=0,m=20)
