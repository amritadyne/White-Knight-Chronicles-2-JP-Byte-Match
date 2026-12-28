from hv1 import *; import itertools
s=open(S+'/hp/lit_00d738a8.cpp').read(); init('00d738a8',s); J=[]
o=re.search(r'inline void sc\(const V4_& a, const V4_& b\) \{ q = (.*?); \}',s); 
P=lambda v,k:'vec_perm(%s.q, %s.q, %s_())'%(v,v,k)
F=['q = %s;'%o[1],'const V4 x = vec_madd(%s, %s, ZERO()); q = vec_nmsub(%s, %s, x);'%(P('a','pa'),P('b','pb'),P('a','pb'),P('b','pa')),'const V4 y = %s; const V4 x = vec_madd(%s, y, ZERO()); q = vec_nmsub(%s, %s, x);'%(P('b','pb'),P('a','pa'),P('a','pb'),P('b','pa')),
'const V4 x1 = %s, x2 = %s; const V4 x = vec_madd(%s, %s, ZERO()); q = vec_nmsub(x1, x2, x);'%(P('a','pb'),P('b','pa'),P('a','pa'),P('b','pb')),
'const B4 B = pb_(), A = pa_(); q = vec_nmsub(vec_perm(a.q, a.q, B), vec_perm(b.q, b.q, A), vec_madd(vec_perm(a.q, a.q, A), vec_perm(b.q, b.q, B), ZERO()));','const B4 A = pa_(), B = pb_(); q = vec_nmsub(vec_perm(a.q, a.q, B), vec_perm(b.q, b.q, A), vec_madd(vec_perm(a.q, a.q, A), vec_perm(b.q, b.q, B), ZERO()));',
'const V4 y = %s, z = %s; q = vec_nmsub(%s, %s, vec_madd(z, y, ZERO()));'%(P('b','pb'),P('a','pa'),P('a','pb'),P('b','pa'))]
m=re.search(r'V4_ ab, ac, e1, e2, n, q; (.*?) if \(',s); D=['ab.ss(a, p);','ac.ss(b, p);','e1.ss(b, a);','e2.ss(c, a);','n.sc(e1, e2);','q.sc(ab, ac);']
for (k,f) in enumerate(F):
  for p in itertools.permutations(range(6)):
    if p.index(4)<max(p.index(2),p.index(3)) or p.index(5)<max(p.index(0),p.index(1)): continue
    J.append((s.replace(o[0],'inline void sc(const V4_& a, const V4_& b) { %s }'%f).replace(m[1],' '.join(D[i] for i in p)),(k,p)))
ev(J,out='hp/kj1',top=5); raw(open(S+'/hp/kj1.cpp').read(),n=0)
