from hv1 import *; import itertools
s=open(S+'/hp/jv8.cpp').read(); init('00d8b37c',s)
i=s.index('hkV z[2];'); e=s.index('// as'); tail=s[i:e]; print(tail)
L=re.search(r'const hkV\* const g = &t0\.a;.*?r3\.q = d; \}',s).group(0); print(L)
Es=['Ab2& e = *(Ab2*)o; mi(e.m, z[0], z[1]); ma(e.x, z[0], z[1]); e.ex(k);','hkV &v = o[1]; mi(o[0], z[0], z[1]); ma(v, z[0], z[1]); o[0].q = vec_sub(o[0].q, k); v.q = vec_add(v.q, k);','hkV &v = o[1], &u = o[0]; mi(u, z[0], z[1]); ma(v, z[0], z[1]); u.q = vec_sub(u.q, k); v.q = vec_add(v.q, k);','hkV &v = (&((Ab2*)o)->m)[1]; mi(((Ab2*)o)->m, z[0], z[1]); ma(v, z[0], z[1]); ((Ab2*)o)->m.q = vec_sub(((Ab2*)o)->m.q, k); v.q = vec_add(v.q, k);','Ab2& e = *(Ab2*)o; hkV& v = (&e.m)[1]; mi(e.m, z[0], z[1]); ma(v, z[0], z[1]); e.m.q = vec_sub(e.m.q, k); v.q = vec_add(v.q, k);','Ab2& e = *(Ab2*)o; ma(e.x, z[0], z[1]); mi(e.m, z[0], z[1]); e.ex(k);']
Ls=['const V4 a = g[0].q, b = g[1].q, c = g[2].q, d = g[3].q;','const V4 b = g[1].q, c = g[2].q, d = g[3].q, a = g[0].q;','const V4 d = g[3].q, a = g[0].q, b = g[1].q, c = g[2].q;','const V4 d = g[3].q, c = g[2].q, b = g[1].q, a = g[0].q;','const V4 a = g[0].q, c = g[2].q, b = g[1].q, d = g[3].q;']
Ss=['r0.q = a; r1.q = b; r2.q = c; r3.q = d;','r3.q = d; r0.q = a; r1.q = b; r2.q = c;','r3.q = d; r2.q = c; r1.q = b; r0.q = a;']
G=['const hkV* const g = &t0.a;','const hkV* const g = (const hkV*)&t0; ']
Mx=re.search(r'V4 x = vec_madd\(vec_splat\(q.*?o\[i\]\.q = x;',s).group(0)
Ms=[Mx,Mx.replace('V4 x = vec_madd(vec_splat(q.q, 0), a.q, d.q);','const V4 xx = vec_splat(q.q, 0); const V4 dd = d.q; V4 x = vec_madd(xx, a.q, dd);')]
E0='Ab2& e = *(Ab2*)o; mi(e.m, z[0], z[1]); ma(e.x, z[0], z[1]); e.ex(k);'; assert E0 in s
J=[(s.replace(E0,x).replace(Ls[0],l).replace(Ss[0],q).replace(Mx,m),(a,b,c,d)) for (a,x),(b,l),(c,q),(d,m) in itertools.product(enumerate(Es),enumerate(Ls),enumerate(Ss),enumerate(Ms))]
R=ev(J,out='hp/jv9',top=5); j=min(range(len(R)),key=lambda k:R[k][1]); print(R[j]); open(S+'/hp/jv9.cpp','w').write(J[j][0]); raw(J[j][0],n=0,m=60)
