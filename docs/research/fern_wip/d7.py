import d6; from d6 import *
F.clear()
# order of construction and named temporaries, setter argument order swapped
st='%s a.q = p;'%SB2['a'].replace('@','q')
base={'1':'void set(const Vx& x, const Vx& y) { Qd q = y.q; Qd p = x.q; %s }'%st,'2':'void set(Qd p, Qd q) { %s }'%st,'3':'void set(const Qd& p, const Qd& q) { %s }'%st,'4':'void set2(const Qd& q, const Qd& p) { %s }'%st,'5':'void set2(Qd q, Qd p) { %s }'%st}
for bk,bv in base.items():
  for tk,tv in {'a':'o->bd.set(Vx(v[0], v[1], v[2])Z, Vx(v[3], v[4], v[5])Z);','b':'Vx p(v[0], v[1], v[2]); Vx q(v[3], v[4], v[5]); o->bd.set(pZ, qZ);','c':'Vx q(v[3], v[4], v[5]); Vx p(v[0], v[1], v[2]); o->bd.set(pZ, qZ);','d':'Vx p(v[0], v[1], v[2]); Qd p1 = p.q; Vx q(v[3], v[4], v[5]); Qd q1 = q.q; o->bd.set(p1, q1);','e':'Vx q, p; p = Vx(v[0], v[1], v[2]); q = Vx(v[3], v[4], v[5]); o->bd.set(pZ, qZ);','f':'Vx p(v[0], v[1], v[2]); Vx q(v[3], v[4], v[5]); Qd q1 = q.q; Qd p1 = p.q; o->bd.set(p1, q1);'}.items():
    t=tv.replace('Z','' if bk=='1' else '.q')
    if bk=='1' and tk in 'df': continue
    if bk in '45': 
      import re
      t=re.sub(r'set\((.*)Z?, (Vx\(v\[3.*?\).*?|q.*?)\);',r'set2(\2, \1);',t)
    A_('00b1b0e4',bk+tk,z2.replace(cur,bv).replace(TC['a'],t))
if __name__=='__main__': main()
