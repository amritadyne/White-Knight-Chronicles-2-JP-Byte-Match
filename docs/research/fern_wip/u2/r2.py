import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/q2.py').read(); T2=t; exec(t[:t.index("H=ND+NX+'struct Vc")]); t=open(S+'/u2/q3.py').read()
exec(t[t.index("H=ND+'struct Dv"):t.index("go('00a803bc',O)")])
NS2=['template<class T> static inline T* nxt(Nd* s) { if (s->m_4->m_8 < 0) return 0; return (T*)s->m_4; }\n','template<class T> static inline void* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return n; }\n','template<class T> static inline bool nx2(T*& r) { Nd* n = r->m_4; if (n->m_8 < 0) return false; r = (T*)n; return true; }\n']
for n in NS2[:2]:
  for l in ('Dv* d = (Dv*)nxt<Dv>(&g_01534b84_.m_68); while (d) { void* n = nxt<Dv>(d); BD d = (Dv*)n; }','Dv* n; for (Dv* d = (Dv*)nxt<Dv>(&g_01534b84_.m_68); d; d = n) { n = (Dv*)nxt<Dv>(d); BD }','Dv* d = (Dv*)nxt<Dv>(&g_01534b84_.m_68); Dv* n; if (d) do { n = (Dv*)nxt<Dv>(d); BD } while ((d = n) != 0);'):
    O.append(ND+n+H[len(ND):]+'void f() { %s }\n// as ._Z1fv 00a803bc\n'%l.replace('BD',bd))
# return value variants : node saved separately
for l in ('Dv* d = nxt<Dv>(&g_01534b84_.m_68); while (d) { Nd* m = d->m_4; Dv* n = (Dv*)m; if (m->m_8 < 0) n = 0; BD d = n; }','Dv* d = nxt<Dv>(&g_01534b84_.m_68); while (d) { Nd* m = d->m_4; if (m->m_8 < 0) m = 0; BD d = (Dv*)m; }','Dv* d = nxt<Dv>(&g_01534b84_.m_68); while (d) { Nd* m = d->m_4; Dv* n; if (m->m_8 < 0) { m = 0; n = 0; } else n = (Dv*)m; BD if (!m) break; d = n; }','Dv* d = nxt<Dv>(&g_01534b84_.m_68); while (d) { Nd* m = d->m_4; if (m->m_8 < 0) m = 0; BD if (!m) break; d = (Dv*)m; }','for (Dv* d = nxt<Dv>(&g_01534b84_.m_68), *n; d ? (n = nxt<Dv>(d), true) : false; d = n) { BD }'):
    O.append(ND+NX+H[len(ND):]+'void f() { %s }\n// as ._Z1fv 00a803bc\n'%l.replace('BD',bd))
r=bat.score('00a803bc',O)[0]; print(len(O),r); go('00a803bc',[O[r.index(min(r))]])
