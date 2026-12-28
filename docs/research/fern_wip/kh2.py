from hv1 import *; from pm import PM as A; import itertools
s=open(S+'/hp/v_00c894f0.cpp').read(); init('00c894f0',s); J=[]
i=s.index('if (ab('); e=s.index('W c; c.crs')
F=['if (ab(m.%s.len2() - 1.0f) > t) return false; ','if (t < ab(m.%s.len2() - 1.0f)) return false; ','if (!(ab(m.%s.len2() - 1.0f) <= t)) return false; ','{ const float d = ab(m.%s.len2() - 1.0f); if (t < d) return false; } ']
for a,b,c in itertools.product(range(4),repeat=3): J.append((s[:i]+F[a]%'a'+F[b]%'b'+F[c]%'c'+s[e:],(a,b,c)))
J.append((s[:i]+'for (int i = 0; i < 3; i++) if (ab(m.col(i).len2() - 1.0f) > t) return false; '+s[e:],'loop')); J.append((s[:i]+'for (int i = 0; i < 3; i++) if (t < ab(m.col(i).len2() - 1.0f)) return false; '+s[e:],'loop2'))
ev(J,out='hp/kh2a',top=3); raw(open(S+'/hp/kh2a.cpp').read(),n=0,m=20)
s=open(S+'/hp/v_00fc5218.cpp').read().replace('virtual int ty();','virtual void V08(); virtual int ty();'); init('00fc5218',s); ev([(s,0)],out='hp/kh2b'); raw(s,n=0,m=20)
t=s.replace('asm(".fn_01057544");','asm(".fn_01057544"); extern "C" void stub_c(Ov*, void*) asm(".fn_01057554"); extern char gs[];').replace('virtual int ty(); }','virtual int ty(); char p[168]; int m_172; }').replace('stub_a(o, s, 0);','stub_a(o, s, 1); o->m_172 = 0;').replace('stub_b(o, s, 0);','stub_b(o, s, 1); stub_c(o, gs);').replace('00fc5218','00fc50d0')
init('00fc50d0',t); J=[(t,0),(t.replace('extern char gs[]','extern void* gs'),1)]; ev(J,out='hp/kh2c'); raw(open(S+'/hp/kh2c.cpp').read(),n=0,m=30)
s=open(S+'/hp/v_00d9fc18.cpp').read(); init('00d9fc18',s); i=s.index('{',s.index('hkBool f_('))+1; e=s.index('}\n// as'); J=[]
D=['W ab; ab.sub(a, b);','W ac; ac.sub(a, c);','W ba; ba.sub(b, a);','W bc; bc.sub(b, c);','W n; n.crs(ab, ac);','W m; m.crs(ba, bc);']
T=['if (n.len2() < t || m.len2() < t) return true; ','if (n.len2() < t) return true; if (m.len2() < t) return true; ']
G='W g; g.sub(c, b); '
Q=['const float x = ab.len2(), y = g.dot3(ab), z = g.len2(); UF u; u.i[0] = 0; ','const float y = ab.dot3(g), x = ab.len2(), z = g.len2(); UF u; u.i[0] = 0; ']
R=['return x * z - y * y == u.f[0]; ','if (x * z - y * y == u.f[0]) return true; return false; ','return z * x - y * y == u.f[0]; ','if (z * x - y * y == u.f[0]) return true; return false; ']
for p in itertools.permutations(range(6)):
  if p.index(4)<max(p.index(0),p.index(1)) or p.index(5)<max(p.index(2),p.index(3)) or p.index(4)>p.index(5) or p[0]!=0: continue
  for (a,x),(b,y),(c,r) in itertools.product(enumerate(T),enumerate(Q),enumerate(R)): J.append((s[:i]+' '.join(D[k] for k in p)+' '+x+G+y+r+s[e:],(p,a,b,c)))
print(len(J)); ev(J,out='hp/kh2d',top=5); raw(open(S+'/hp/kh2d.cpp').read(),n=0,m=40)
