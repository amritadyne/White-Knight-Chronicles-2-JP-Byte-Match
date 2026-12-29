import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/00681ebc.cpp').read(); print(ns(s)); i=s.rindex('if (a) {'); H=s[:i]; print(s[i:])
P=['return *e ? *e : "";','const char* p = *e; if (!p) p = ""; return p;','const char* p = *e; return p ? p : "";','if (!*e) return ""; return *e;']
c1='const char** e = fn_00033138(s->k36->k4016, id, 1); if (e) {'
E=['fn_005eb8b8(s->k36, sx(e)); fn_00bc7eb0(m, w, sx(e), fn_00048e64(m, 126, 100)); }','S::T* k = s->k36; fn_005eb8b8(k, sx(e)); fn_00bc7eb0(m, w, sx(e), fn_00048e64(m, 126, 100)); }','fn_005eb8b8(s->k36, sx(e)); const char* x = sx(e); fn_00bc7eb0(m, w, x, fn_00048e64(m, 126, 100)); }','{ const char* x = sx(e); fn_005eb8b8(s->k36, x); } { const char* x = sx(e); fn_00bc7eb0(m, w, x, fn_00048e64(m, 126, 100)); } }','fn_005eb8b8(s->k36, sx(e)); const char* x = *e; if (!x) x = ""; fn_00bc7eb0(m, w, x, fn_00048e64(m, 126, 100)); }','const char* x = *e; if (!x) x = ""; fn_005eb8b8(s->k36, x); x = *e; if (!x) x = ""; fn_00bc7eb0(m, w, x, fn_00048e64(m, 126, 100)); }']
F=['fn_005eb8b8(s->k36, sx(e)); fn_00bc7eb0(m, w, sx(e), 126); }','fn_005eb8b8(s->k36, sx(e)); const char* x = sx(e); fn_00bc7eb0(m, w, x, 126); }','const char* x = *e; if (!x) x = ""; fn_005eb8b8(s->k36, x); x = *e; if (!x) x = ""; fn_00bc7eb0(m, w, x, 126); }']
G=['if (a) { @E return 0; } if (b) { @F } return 0; }','if (!a) { if (!b) return 0; @F } else { @E } return 0; }','if (a) { @E } else if (b) { @F } return 0; }','const char** e; if (a) { @H } else if (b) { @J } return 0; }','if (a) { @E return 0; } if (!b) return 0; @F return 0; }']
def sc1(t): return ns(t)
from multiprocessing import Pool
J=[]
for p,e,f,g in itertools.product(P,E,F,G):
    t=re.sub(r'sx\(const char\*\* e\) \{.*\}',lambda m:'sx(const char** e) { '+p+' }',H)+g.replace('@E',c1+' '+e).replace('@F',c1+' '+f).replace('@H',(c1+' '+e).replace('const char** e','e')).replace('@J',(c1+' '+f).replace('const char** e','e'))+'\n'
    J.append((t,P.index(p),E.index(e),F.index(f),G.index(g)))
S=Pool(4).map(sc1,[j[0] for j in J]); o=sorted(range(len(J)),key=lambda k:S[k]); print([(S[k],J[k][1:]) for k in o[:8]]); open('build/heron/uk/00681ebc.cpp','w').write(J[o[0]][0])
