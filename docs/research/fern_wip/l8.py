import l3; from l3 import *
from l7 import tm
from pure import pure
F.clear()
I='struct It { Nd* p; It(Nd* q) : p(q) {} It() {} bool operator==(const It& o) const { return EQ; } Nd* nd() const { return p; } }; It en() const { return It(h); } '
NF={
'g':'It find(const Bf& k) { It w(lb(k)); It r = en(); if (!(w == en() || lt(k.p, w.p->k.p))) r = w; return r; }',
'h':'It find(const Bf& k) { It w(lb(k)); It r(0); if (w == en() || lt(k.p, w.p->k.p)) r = en(); else r = w; return r; }',
'i':'It find(const Bf& k) { It w(lb(k)); return It(w == en() || lt(k.p, w.p->k.p) ? h : w.p); }',
'j':'It find(const Bf& k) { It w(lb(k)); Nd* r; if (w == en() || lt(k.p, w.p->k.p)) r = h; else r = w.p; return It(r); }',
'k':'It find(const Bf& k) { It w(lb(k)); It e = en(); const It& r = (w == en() || lt(k.p, w.p->k.p)) ? e : w; return r; }',
'l':'It find(const Bf& k) { It w(lb(k)); return (w == en() || lt(k.p, w.p->k.p)) ? en() : w; }',
'm':'It find(const Bf& k) { It w(lb(k)); It e; return (w == en() || lt(k.p, w.p->k.p)) ? (e = en(), e) : w; }',
'n':'It find(const Bf& k) { It w(lb(k)); return *(w == en() || lt(k.p, w.p->k.p) ? &(const It&)en() : &w); }',
}
for x in ('00b0ca50',):
   for c in ('1','2','0'):
    for f in NF:
     for q in ('p == o.p','o.p == p'):
      l3.FI[f]=I.replace('EQ',q)+NF[f]
      for g in 'CF':
       s=mk(x,int(c),f,'0',g).replace('Nd* w = find','It w = find').replace('w == h)','w == en())').replace('w == h ?','w == en() ?').replace('return w->v','return w.p->v').replace(': w->v',': w.p->v')
       s=s.replace('It w = find(s);','It w = find(Bf(s));')
       F.setdefault(x,[]).append((c+f+g+q[0],pure(tm(s,3))))
flags(['-O3'])
if __name__=='__main__':
  for x in F: go(x,F[x],14,60)
