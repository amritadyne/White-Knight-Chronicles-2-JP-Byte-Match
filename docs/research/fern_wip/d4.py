import d3; from d3 import *
F.clear()
OP='Vx& operator=(const Vx& o) { q = o.q; return *this; }'; assert OP in z2
OPS={'0':OP,'1':'Vx& operator=(Vx o) { q = o.q; return *this; }','2':'Vx& operator=(const Vx& o) { Qd t = o.q; q = t; return *this; }','3':'','4':'Vx& operator=(const Vx& o) { q = o.gt(); return *this; } Qd gt() const { return q; }'}
BODY=['a = x; b = y;','b = y; a = x;','Vx q(y), p(x); b = q; a = p;','Vx p(x), q(y); b = q; a = p;','Vx q = y; Vx p = x; a = p; b = q;','const Qd q = y.q; const Qd p = x.q; b.q = q; a.q = p;','a.q = x.q; b.q = y.q;','b.q = y.q; a.q = x.q;','Bd2 t; t.b = y; t.a = x; *(Bd2*)this = t;','Bd2 t; t.a = x; t.b = y; a = t.a; b = t.b;']
for ok,op in OPS.items():
 for i,b in enumerate(BODY):
  for s in ('const Vx& x, const Vx& y','Vx x, Vx y'):
   for ck in ('a','b'):
    A_('00b1b0e4',ok+str(i)+('r' if '&' in s else 'v')+ck,z2.replace(cur,'void set(%s) { %s }'%(s,b)).replace(OP,op).replace(TC['a'],TC[ck]))
if __name__=='__main__': main()
