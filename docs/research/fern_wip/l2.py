import l1; from l1 import *
import re
o=dict(F); F.clear()
G=[('i','Nd* fs(const char* s) { return find(Bf(s)); } Nd* en() { return h; }'),('g','')]
for x in ('00b0ca50','00b0c244','00b217a4'):
    seen=set()
    for l,s in o[x]:
        if l in seen: continue
        seen.add(l)
        i=s.index('struct T { int z[4]; Tr m;'); h=s[:i]
        for tn,(mm,use) in {
          'A':('Nd* fs(const char* s) { return find(Bf(s)); }','Nd* w = t->m.fs(s);'),
          'B':('Rx* gt(const char* s) { Nd* w = find(Bf(s)); return w == h ? 0 : w->v; }',None),
          'C':('Rx* gt(const char* s) { Nd* w; { Bf k(s); w = find(k); } if (w == h) return 0; return w->v; }',None),
          'D':('struct It { Nd* p; It(Nd* q) : p(q) {} bool operator==(const It& o) const { return p == o.p; } }; It fi(const Bf& k) { return It(find(k)); } It en() { return It(h); } Rx* gt(const char* s) { It w = fi(Bf(s)); if (w == en()) return 0; return w.p->v; }',None),
          'E':('Rx* gt(const char* s) { Bf k(s); Nd* w = find(k); if (w == h) return 0; return w->v; }',None)}.items():
            hh=h.replace('Nd* find(const Bf& k)',mm+' Nd* find(const Bf& k)')
            sg='._Z1fP1TPKc '+x+'\n'
            if x!='00b217a4':
                b='return t->m.gt(s);' if use is None else use+' return w == t->m.h ? 0 : w->v;'
                t=hh+'struct T { int z[4]; Tr m; };\nRx* f(T* t, const char* s) { '+b+' }\n// as '+sg
            else:
                b='Rx* r = t->m.gt(s); if (r) return r; return t->d;' if use is None else use+' if (w != t->m.h && w->v) return w->v; return t->d;'
                t=hh+'struct T { int z[4]; Tr m; Rx* d; };\nRx* f(T* t, const char* s) { '+b+' }\n// as '+sg
            F.setdefault(x,[]).append((l+tn,t))
if __name__=='__main__': main()
