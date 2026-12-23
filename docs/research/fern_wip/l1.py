import k9; from k9 import *
import re
o=dict(F); F.clear()
s=dict(o['00b645f8'])['2']
m=re.search(r'm4\.a = v0.*?m4\.d = v3;',s)[0]
for q in itertools.permutations('abcd'):
    F.setdefault('00b645f8',[]).append((''.join(q),s.replace(m,' '.join('m4.%s = v%d;'%(c,'abcd'.index(c)) for c in q))))
for i,e in enumerate(('struct E { int a, b, c; Op p, q; };','struct E { int a, b, c; Op p, q; E(const E& o) : a(o.a), b(o.b), c(o.c), p(o.p), q(o.q) {} };','struct I3 { int a, b, c; };\nstruct E { I3 i; Op p, q; };','struct E { int a, b, c; Op p, q; E(const E& o) : p(o.p), q(o.q) { a = o.a; b = o.b; c = o.c; } };','struct A { int a, b, c; };\nstruct B2 : A { Op p; };\nstruct E : B2 { Op q; };')):
    F.setdefault('00c6f218',[]).append((str(i),W+PL2+OPD+e+'\nvoid f(Ar<E>* a, const E& e) { a->push(e); }\n// as ._Z1fP2ArI1EERKS0_ 00c6f218\n'))
BFS={'d':'struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} Bf(const char* s) : n(0) { p = dup(s, n); } static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } ~Bf() { DT } };\n',
'a':'struct Al { u32 n; Al() : n(0) {} };\nstruct Bf : Al { char* p; Bf(const char* s) : p(dup(*this, s)) {} static char* dup(Al& a, const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; a.n = m; fn_00bc87a0(q, s); return q; } ~Bf() { DT } };\n'}
DTS=('char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0;','char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0;')
VR='struct R { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool v3(int); virtual void v4(); virtual void v5(); virtual int v6(); %s virtual const char* v14(); };\n'%' '.join('virtual void v%d();'%i for i in range(7,14))
LTS=('if (!a) return b != 0; if (!b) return false; return fn_00bc97a0(a, b) < 0;','if (a) { if (b) return fn_00bc97a0(a, b) < 0; return false; } return b != 0;')
MP='extern "C" int fn_00bc97a0(const char*, const char*) throw();\nstatic inline bool lt(const char* a, const char* b) { %s }\nstruct Nd { Nd *l, *p, *r; Bf k; Rx* v; char c; bool nil; };\nstruct Tr { int z; Nd* h; int n; Nd* lb(const Bf& k) { Nd* w = h; Nd* n = w->p; while (!n->nil) { if (lt(n->k.p, k.p)) n = n->r; else { w = n; n = n->l; } } return w; } Nd* find(const Bf& k) { Nd* w = lb(k); return (w == h || lt(k.p, w->k.p)) ? h : w; } };\n'
MP2=MP.replace('return (w == h || lt(k.p, w->k.p)) ? h : w;','if (w != h && !lt(k.p, w->k.p)) return w; return h;')
for bn,b in BFS.items():
  for di,d in enumerate(DTS):
    P0=re.sub(r'struct Bf \{.*?\n',lambda m:b.replace('DT',d),PF,1)
    for bb in ('r->v4(); while (r->v3(0)) { if (r->v6() != 51) continue; fn_00c6ffa0(t->l, Bf(r->v14())); } r->v5();','r->v4(); while (r->v3(0)) { if (r->v6() == 51) fn_00c6ffa0(t->l, Bf(r->v14())); } r->v5();'):
        F.setdefault('00b1793c',[]).append((bn+str(di),W+P0+VR+'extern "C" void fn_00c6ffa0(void*, const Bf&);\nstruct T { int z[7]; int l[3]; };\nvoid f(void*, R* r, T* t) { '+bb+' }\n// as ._Z1fPvP1RP1T 00b1793c\n'))
    for li,l in enumerate(LTS):
      for mi,mp in enumerate((MP,MP2)):
        h=W+P0+mp%l
        for x in ('00b0ca50','00b0c244'):
          for r in ('Nd* w = t->m.find(Bf(s)); return w == t->m.h ? 0 : w->v;','Nd* w = t->m.find(Bf(s)); if (w == t->m.h) return 0; return w->v;'):
            F.setdefault(x,[]).append((bn+str(di)+str(li)+str(mi),h+'struct T { int z[4]; Tr m; };\nRx* f(T* t, const char* s) { '+r+' }\n// as ._Z1fP1TPKc '+x+'\n'))
        F.setdefault('00b217a4',[]).append((bn+str(di)+str(li)+str(mi),h+'struct T { int z[4]; Tr m; Rx* d; };\nRx* f(T* t, const char* s) { Nd* w = t->m.find(Bf(s)); if (w != t->m.h && w->v) return w->v; return t->d; }\n// as ._Z1fP1TPKc 00b217a4\n'))
if __name__=='__main__': main()
