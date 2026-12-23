import l3; from l3 import *
import l8,l9
from l7 import tm
from pure import pure
F.clear()
x='00b0ca50'
Is={'b':'struct CI { Nd* p; CI(Nd* q) : p(q) {} CI() {} bool operator==(const CI& o) const { return p == o.p; } bool operator!=(const CI& o) const { return !(*this == o); } }; struct It : CI { It(Nd* q) : CI(q) {} It() {} }; It en() { return It(h); } ',
'c':'struct It { Nd* p; It(Nd* q) : p(q) {} It(const It& o) : p(o.p) {} bool operator==(const It& o) const { return p == o.p; } bool operator!=(const It& o) const { return p != o.p; } }; It en() { return It(h); } ',
'd':'struct CI { Nd* p; CI() : p(0) {} CI(Nd* q) : p(q) {} bool operator==(const CI& o) const { return p == o.p; } bool operator!=(const CI& o) const { return p != o.p; } }; struct It : CI { It() {} It(Nd* q) : CI(q) {} }; It en() { return It(h); } '}
FF={'l':'It find(const Bf& k) { It w(lb(k)); return (w == en() || lt(k.p, w.p->k.p)) ? en() : w; }',
'1':'It find(const Bf& k) { It w = lbi(k); return (w == en() || lt(k.p, w.p->k.p)) ? en() : w; } It lbi(const Bf& k) { return It(lb(k)); }',
'2':'It find(const Bf& k) { It w = lbi(k); if (w == en() || lt(k.p, w.p->k.p)) return en(); return w; } It lbi(const Bf& k) { return It(lb(k)); }',
'3':'It find(const Bf& k) { It w = lbi(k); if (w != en() && !lt(k.p, w.p->k.p)) return w; return en(); } It lbi(const Bf& k) { return It(lb(k)); }',
'4':'It find(const Bf& k) { It w = lbi(k); if (w == en()) return w; if (lt(k.p, w.p->k.p)) return en(); return w; } It lbi(const Bf& k) { return It(lb(k)); }',
'5':'It find(const Bf& k) { It w = lbi(k); if (w == en()) return en(); return lt(k.p, w.p->k.p) ? en() : w; } It lbi(const Bf& k) { return It(lb(k)); }'}
G={'C':'It w = find(Bf(s)); if (w == en()) return 0; return w.p->v;','G':'It w = find(Bf(s)); if (w != en()) return w.p->v; return 0;','S':'It w(0); { Bf k(s); w = find(k); } if (w == en()) return 0; return w.p->v;','R':'It w = fs(s); if (w == en()) return 0; return w.p->v;'}
for c in (0,1,5,7,9,10):
  for i in Is:
    for f in FF:
      for g in G:
        l3.FI['z']=Is[i]+FF[f]+(' It fs(const char* s) { return find(Bf(s)); }' if g=='R' else '')
        s=mk(x,c,'z','0','C')
        s=re.sub(r'Rx\* gt\(const char\* s\) \{.*?\} \};',lambda m:'Rx* gt(const char* s) { '+G[g]+' } };',s)
        F.setdefault(x,[]).append(('%d%s%s%s'%(c,i,f,g),pure(tm(s,3)).replace('w.p->k.p)','w.p->k.p)')))
flags(['-O3'])
if __name__=='__main__':
  for x in F: go(x,F[x],14,60)
