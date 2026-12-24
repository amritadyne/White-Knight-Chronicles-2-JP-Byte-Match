import mw3; from mw3 import *
F.clear()
from mam import main
import itertools as it
LP=['N** d = v->d; u32 n = v->n; for (N** i = d; i != d + n; ++i) { N* o = *i; %s }','u32 n = v->n; N** d = v->d; for (N** i = d; i != d + n; ++i) { N* o = *i; %s }','u32 n = v->n; N** d = v->d; N** i = d; while (i != &d[n]) { N* o = *i++; %s }','V w = *v; for (N** i = w.d; i != w.d + w.n; ++i) { N* o = *i; %s }','N** d = v->d; int n = v->n; for (N** i = d; i != d + n; ++i) { N* o = *i; %s }','N** d = v->d; u32 n = v->n; N** i = d; if (i != d + n) { do { N* o = *i; ++i; %s } while (i != d + n); }','N** d = v->d; u32 n = v->n; for (u32 k = 0; k != n; ++k) { N* o = d[k]; %s }']
EQ=['if (a && b) return fn_00bc97a0(a, b) == 0; return a == b;','if (!a || !b) return a == b; return fn_00bc97a0(a, b) == 0;','if (a == 0) return b == 0; return b && !fn_00bc97a0(a, b);','if (b) return a && !fn_00bc97a0(a, b); return !a;']
for a,o in (('00b20f0c',10),('00b212f8',7)):
 P=[]
 for e in EQ:
  for l in LP:
   for w in ('%s return 0;','N* r = 0; %s return r;'):
    P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstruct N { int x[3]; const char* s; }; struct V { int x; u32 n; N** d; }; struct T { int x[%d]; V v; };\nstatic inline bool eq(const char* a, const char* b) { %s }\nN* f(T* t, const char* s) { V* v = &t->v; %s }'%(o,e,w%(l%('if (eq(o->s, s)) return o;' if 'r;' not in w else 'if (eq(o->s, s)) { r = o; break; }'))))
 C(a,'P1TPKc',*P)
P=[]
for e in EQ:
 for l in LP:
  for w in ('N* r = t; if (!eq(t->nm, s)) { r = 0; V* v = &t->v; %s } return r;','if (eq(t->nm, s)) return t; V* v = &t->v; N* r = 0; %s return r;'):
   for b in ('r = o->fd(s); if (r) break;',):
    P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstatic inline bool eq(const char* a, const char* b) { %s }\nstruct N; struct V { int x; u32 n; N** d; };\nstruct N { %s virtual N* fd(const char* s); int x[2]; const char* nm; int y[52]; V v; };\nN* f(N* t, const char* s) { %s }'%(e,' '.join('virtual void v%d();'%i for i in range(9)),w%(l%b)))
C('00b69814','P1NPKc',*P)
P=[]
for fd in ('E* d = v->d; int n = v->n; for (int i = 0; i != n; i++) if (eq(d[i].s, s)) return i; return -1;','int n = v->n; for (int i = 0; i < n; i++) if (eq(v->d[i].s, s)) return i; return -1;','V w = *v; for (int i = 0; i != w.n; i++) if (eq(w.d[i].s, s)) return i; return -1;','for (int i = 0, n = v->n; i != n; ++i) { if (eq(v->d[i].s, s)) return i; } return -1;'):
 for eq in ('a && b ? fn_00bc97a0(a, b) == 0 : a == b','a && !fn_00bc97a0(a, b)'):
  for b in ('if (t->v.n == 0) { r->i = 0; return r; } int i = fd(&t->v, "x"); if (i == -1) i = 0; r->i = i; return r;','if (t->v.n == 0) { r->i = 0; return r; } int i = fd(&t->v, "x"); if (i == -1) { r->i = 0; return r; } r->i = i; return r;','int i = 0; if (t->v.n) { i = fd(&t->v, "x"); if (i == -1) i = 0; } r->i = i; return r;'):
   P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstatic inline bool eq(const char* a, const char* b) { return %s; }\nstruct E { int x; const char* s; int y[3]; }; struct V { int x; int n; E* d; }; struct T { int x[4]; V v; };\nstruct R { int i; };\nstatic inline int fd(V* v, const char* s) { %s }\nR* f(R* r, T* t) { %s }'%(eq,fd,b))
C('00b2168c','P1RP1T',*P)
G4=[(k,s) for k,s in mw3.F.get('00b2e4dc',[])]
F['00b2e4dc']=[(k+x,s.replace('fn_0105af08(this, 0);',a).replace('fn_0105af28(this);',b).replace('g.m.lk()',c).replace('g.m.ul()',c.replace('lk','ul'))) for k,s in mw2.F.get('00b2e4dc',[]) for x,a,b,c in ()]
if __name__=='__main__': main()
