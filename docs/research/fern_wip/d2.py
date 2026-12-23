import d1; from d1 import *
z1=dict(F['00b1b0e4'])['1int']; F.clear()
cur=X['d']; assert cur in z1
SV=dict(X); SV.update({'s'+k:v for k,v in SX.items()}); SV.update({'t'+k:v for k,v in S2.items()})
SV['m']='void set(const Vx& x, const Vx& y) { b = y; a = x; }'; SV['n']='void set(const Vx& x, const Vx& y) { Bd2 t; t.a = x; t.b = y; *(Bd2*)this = t; }'
SV['o']='void set(const Vx& x, const Vx& y) { Qd q = y.q; Qd p = x.q; b.q = q; a.q = p; }'; SV['p']='void set(const Vx& x, const Vx& y) { a.q = x.q; b.q = y.q; }'; SV['q']='void set(const Vx& x, const Vx& y) { b.q = y.q; a.q = x.q; }'
TT={'':TC['a'],'w':TC['b'],'v':'Vx q(v[3], v[4], v[5]); Vx p(v[0], v[1], v[2]); o->bd.set(p, q);','x':'Vx p(v[0], v[1], v[2]); Vx q(v[3], v[4], v[5]); o->bd.a = p; o->bd.b = q;','y':'Vx p(v[0], v[1], v[2]); Vx q(v[3], v[4], v[5]); o->bd.b = q; o->bd.a = p;','z':'o->bd.a = Vx(v[0], v[1], v[2]); o->bd.b = Vx(v[3], v[4], v[5]);'}
for k,v in SV.items():
  for w,t in TT.items():
    if w in 'xyz' and w and k!='a': continue
    A_('00b1b0e4',k+'_'+w,z1.replace(cur,v).replace(TC['a'],t))
if __name__=='__main__': main()
