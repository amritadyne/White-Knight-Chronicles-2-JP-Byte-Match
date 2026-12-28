from hv1 import *; import itertools
s=open(S+'/hp/jz2b.cpp').read(); init('00d738a8',s); i=s.index('{',s.index('int f_('))+1; e=s.index('}\n// as'); c0=s.index('static inline V4 crs('); c1=s.index('\n',c0)
C=['{ V4 x = vec_madd(vec_perm(a, a, pa), vec_perm(b, b, pb), ZERO()); return vec_nmsub(vec_perm(a, a, pb), vec_perm(b, b, pa), x); }',
'{ const V4 a1 = vec_perm(a, a, pa), b1 = vec_perm(b, b, pb), a2 = vec_perm(a, a, pb), b2 = vec_perm(b, b, pa); const V4 x = vec_madd(a1, b1, ZERO()); return vec_nmsub(a2, b2, x); }',
'{ const V4 b1 = vec_perm(b, b, pb), a1 = vec_perm(a, a, pa); const V4 x = vec_madd(a1, b1, ZERO()); const V4 a2 = vec_perm(a, a, pb), b2 = vec_perm(b, b, pa); return vec_nmsub(a2, b2, x); }',
'{ const V4 a1 = vec_perm(a, a, pa), b1 = vec_perm(b, b, pb); const V4 x = vec_madd(a1, b1, ZERO()); const V4 b2 = vec_perm(b, b, pa), a2 = vec_perm(a, a, pb); return vec_nmsub(a2, b2, x); }']
H=['static inline V4 crs(V4 a, V4 b) ','static inline V4 crs(const V4& a, const V4& b) ']
D=['const V4 ab = vec_sub(a.q, p.q);','const V4 ac = vec_sub(b.q, p.q);','const V4 e1 = vec_sub(b.q, a.q);','const V4 e2 = vec_sub(c.q, a.q);','const V4 n = crs(e1, e2);']
Dh=[x.replace('const V4 ','hkV ').replace(' = ','; X.q = ') for x in D]
def hh(x): v=re.match(r'hkV (\w+)',x); return x.replace('X.q',v[1]+'.q') if v else x
T1='const V4 q = crs(ab, ac); if (hs(vec_madd(q, n, ZERO())) < t) return 0; '
T2='const V4 d = vec_sub(c.q, p.q); const V4 r = crs(ac, d); if (hs(vec_madd(r, n, ZERO())) < t) return 0; const V4 u = crs(d, ab); return !(t > hs(vec_madd(u, n, ZERO()))); '
J=[]
for a,b in itertools.product(range(4),range(2)):
  for p in itertools.permutations(range(5)):
    if p.index(4)<p.index(2) or p.index(4)<p.index(3): continue
    for z in (0,1):
      B=' '.join(D[k] for k in p)+' '+T1+T2
      if z: B=B.replace('const V4 q = crs(ab, ac); ','').replace('const V4 n = crs(e1, e2);','const V4 q = crs(ab, ac); const V4 n = crs(e1, e2);') if p.index(4)==4 else None
      if B: J.append((s[:c0]+H[b]+C[a]+s[c1:i]+B+s[e:],(a,b,p,z)))
print(len(J)); ev(J,out='hp/kd1',top=8); raw(open(S+'/hp/kd1.cpp').read(),n=0,m=60)
