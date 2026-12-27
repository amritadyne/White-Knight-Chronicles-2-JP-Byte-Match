import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/q2.py').read(); exec(t[:t.index("E('00a86b64'")])
B=I('fn_00a8e368(X, 3, 0, 0); fn_00a88434(X); X = -1;','w')
K='static inline void kl(Vc* v, int a, int c) { for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { if (c || v->m_56[i] != a) fn_00a8e368(v->m_56[i], 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } }\nstatic inline void k2(Vc* v) { for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { fn_00a8e368(v->m_56[i], 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } }\n'
H0=H
for p,m in (('void* p','Pv'),('Nd* p','P2Nd'),('Vc* p','P2Vc'),('u32 p','j')):
    H=H0+K
    R=' for (Vc* w = nxt<Vc>(&v->m_16->m_24); w; w = nxt<Vc>(w)) { if (Q && w->m_8 == v->m_8) { '
    O=[]
    for q in ('w != v','w != (Vc*)p'):
        O+=['Vc* v = (Vc*)p; '+A[0]+R.replace('Q',q)+B[0]+' } }','Vc* v = (Vc*)p; kl(v, a, c);'+R.replace('Q',q)+B[0]+' } }','Vc* v = (Vc*)p; kl(v, a, c);'+R.replace('Q',q)+' k2(w); } }','Vc* v = (Vc*)p; kl((Vc*)p, a, c);'+R.replace('Q',q)+' k2(w); } }']
    E('00a85fa8','int a, %s, int c'%p,'i%si'%m,O)
H=ND+'struct Dv : Nd { int m_12; u8 m_16, m_17; }; struct Gd { char z[68]; Nd m_68; }; extern Gd g_01534b84_;\n'+stub('int','stub_00a80090','Dv*, int, int')+stub('void','stub_00a8023c','Dv*')
NS=[NX,'template<class T> static inline Nd* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return n; }\n','template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; T* r = 0; if (n->m_8 >= 0) r = (T*)n; return r; }\n','template<class T> static inline Nd* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }\n']
O=[]
bd='if (d->m_17 && stub_00a80090(d, 2, 1)) stub_00a8023c(d);'
for n in NS:
  for l in ('Dv* d = (Dv*)nxt<Dv>(&g_01534b84_.m_68); while (d) { Nd* n = nxt<Dv>(d); BD d = (Dv*)n; }','Dv* d = (Dv*)nxt<Dv>(&g_01534b84_.m_68); Nd* n; for (; d; d = (Dv*)n) { n = nxt<Dv>(d); BD }','Dv* n; for (Dv* d = (Dv*)nxt<Dv>(&g_01534b84_.m_68); d; d = n) { n = (Dv*)nxt<Dv>(d); BD }','Nd* x = nxt<Dv>(&g_01534b84_.m_68); while (x) { Dv* d = (Dv*)x; x = nxt<Dv>(d); BD }','Dv* n; for (Dv* d = (Dv*)nxt<Dv>(&g_01534b84_.m_68); d && (n = (Dv*)nxt<Dv>(d), 1); d = n) { BD }','Dv* d = (Dv*)nxt<Dv>(&g_01534b84_.m_68); if (d) for (;;) { Dv* n = (Dv*)nxt<Dv>(d); BD if (!n) break; d = n; }'):
      O.append(n+H+'void f() { %s }\n// as ._Z1fv 00a803bc\n'%l.replace('BD',bd))
for i in range(len(O)):
    k=O[i].index('struct Nd'); O[i]=ND+O[i][:k]+O[i][k+len(ND):]
go('00a803bc',O)
