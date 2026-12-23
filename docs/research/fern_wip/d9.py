import d8; from d8 import *
F.clear()
CT='Bd(const Vx& x, const Vx& y) : a(x), b(y) {}'; assert CT in z2
CTS={'0':CT,'1':'Bd(const Vx& x, const Vx& y) { a = x; b = y; }','2':'Bd(Vx x, Vx y) : a(x), b(y) {}','3':'Bd(const Vx& x, const Vx& y) { b = y; a = x; }'}
CPS={'0':'void cp(const Bd& o) { a = o.a; b = o.b; }','1':'void cp(const Bd& o) { b = o.b; a = o.a; }','2':'void cp(Bd o) { a = o.a; b = o.b; }','3':'Bd& operator=(const Bd& o) { a = o.a; b = o.b; return *this; } void cp(const Bd& o) { *this = o; }','4':'void cp(const Bd& o) { *this = o; }'}
U={'a':'o->bd.cp(Bd(Vx(v[0], v[1], v[2]), Vx(v[3], v[4], v[5])));','b':'Vx p(v[0], v[1], v[2]); Vx q(v[3], v[4], v[5]); o->bd.cp(Bd(p, q));','c':'Vx p(v[0], v[1], v[2]); Vx q(v[3], v[4], v[5]); Bd w(p, q); o->bd.cp(w);','d':'o->bd = Bd(Vx(v[0], v[1], v[2]), Vx(v[3], v[4], v[5]));','e':'Bd w(Vx(v[0], v[1], v[2]), Vx(v[3], v[4], v[5])); o->bd.cp(w);'}
VX2=['','Vx(const Vx& o) : q(o.q) {}','Vx(const Vx& o) { q = o.q; }']
for c,ct in CTS.items():
 for p,cp in CPS.items():
  for u,uv in U.items():
   for i,vv in enumerate(VX2[:2]):
    A_('00b1b0e4',c+p+u+str(i),z2.replace(CT,ct+' '+cp).replace(TC['a'],uv).replace('Vx() {}','Vx() {} '+vv))
if __name__=='__main__': main()
