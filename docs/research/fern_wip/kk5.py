from hv1 import *; from pm import PM as A; import itertools
s=A+'''hkBool f_(const W& a, const W& b, const W& c, float t) { BODY }
// as ._Z2f_RK1WS1_S1_f 00d9fc18
'''
init('00d9fc18',s); J=[]
D=['W ab; ab.sub(a, b);','W ac; ac.sub(a, c);','W ba; ba.sub(b, a);','W bc; bc.sub(b, c);','W n; n.crs(ab, ac);','W m; m.crs(ba, bc);']
G=['W g; g.sub(c, b); ']
Q=['const float x = ab.len2(), y = g.dot3(ab), z = g.len2(); ','const float y = ab.dot3(g), x = ab.len2(), z = g.len2(); ','const float z = g.len2(), x = ab.len2(), y = g.dot3(ab); ','const float x = ab.len2(), z = g.len2(), y = g.dot3(ab); ','const float y = g.dot3(ab), z = g.len2(), x = ab.len2(); ']
R=['UF u; u.i[0] = 0; if (x * z - y * y == u.f[0]) return true; return false;','if (x * z - y * y == 0.0f) return true; return false;','UF u; u.i[0] = 0; return x * z - y * y == u.f[0] ? true : false;']
for p in itertools.permutations(range(6)):
  if p.index(4)<max(p.index(0),p.index(1)) or p.index(5)<max(p.index(2),p.index(3)) or p.index(4)>p.index(5) or p.index(0)>p.index(2): continue
  for (b,y),(c,r) in itertools.product(enumerate(Q),enumerate(R)): J.append((s.replace('BODY',' '.join(D[k] for k in p)+' if (n.len2() < t) return true; if (m.len2() < t) return true; '+G[0]+y+r),(p,b,c)))
print(len(J)); ev(J,out='hp/kk5',top=5); raw(open(S+'/hp/kk5.cpp').read(),n=0,m=40)
