from hv1 import *; import itertools
s=open(S+'/hp/kk5.cpp').read(); init('00d9fc18',s); J=[]
i=s.index('if (n.len2()'); e=s.index('W g;'); g=s.index('if (x * z'); h=s.index('}\n// as')
T=['if (n.len2() < t || m.len2() < t) return true; ','if (n.len2() < t) return true; if (m.len2() < t) return true; ','const float l1 = n.len2(); if (l1 < t) return true; const float l2 = m.len2(); if (l2 < t) return true; ','if (t > n.len2()) return true; if (t > m.len2()) return true; ','if (!(n.len2() >= t)) return true; if (!(m.len2() >= t)) return true; ']
E=['if (x * z - y * y == 0.0f) return true; return false; ','return x * z - y * y == 0.0f; ','if (x * z - y * y != 0.0f) return false; return true; ','hkBool r = x * z - y * y == 0.0f; return r; ','const float d = x * z - y * y; if (d == 0.0f) return true; return false; ','if (!(x * z - y * y != 0.0f)) return true; return false; ']
Q=['const float x = %s, z = %s, y = %s; '%q for q in itertools.product(['ab.len2()','ab.dot3(ab)'],['g.len2()','g.dot3(g)'],['g.dot3(ab)','ab.dot3(g)'])]
for (a,t),(b,r),(c,q) in itertools.product(enumerate(T),enumerate(E),enumerate(Q)):
  J.append((s[:i]+t+'W g; g.sub(c, b); '+q+r+s[h:],(a,b,c)))
J.append((s[:i]+'if (n.len2() < t || m.len2() < t || (g_(a, b, c) == 0.0f)) return true; return false; '+s[h:].replace('} \n','}\n'),'z'))
ev(J,out='hp/kk6',top=5); raw(open(S+'/hp/kk6.cpp').read(),n=0,m=40)
