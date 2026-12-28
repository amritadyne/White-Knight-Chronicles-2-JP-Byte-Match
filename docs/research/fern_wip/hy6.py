from hy2 import *
init('00f6ed18',b)
o=re.search(r'struct V3 \{ hkV a, b, c; .*? \} \};',b).group(0) if 0 else b[b.index('struct V3 {'):b.index(' struct A1')]
F=[]
for fld,(p,q,r) in {'hkV a, b, c;':('a.q','b.q','c.q'),'hkV a[3];':('a[0].q','a[1].q','a[2].q'),'V4 a[3];':('a[0]','a[1]','a[2]'),'V4 a, b, c;':('a','b','c'),'struct M { hkV a, b, c; } m;':('m.a.q','m.b.q','m.c.q')}.items():
  N=[p,q,r]
  for l in itertools.permutations(range(3)):
    for s in itertools.permutations(range(3)):
      ld=''.join('const V4 x%d = o.%s; '%(i,N[i]) for i in l); st=''.join('%s = x%d; '%(N[i],i) for i in s)
      F.append('struct V3 { %s void operator=(const V3& o) { %s%s} };'%(fld,ld,st))
      if l==s: F.append('struct V3 { %s V3() {} V3(const V3& o) { %s%s} void operator=(const V3& o) { V3 z(o); %s} };'%(fld,ld,st,''.join('%s = z.%s; '%(N[i],N[i]) for i in s)))
  F.append('struct V3 { %s void operator=(const V3& o) { V4* d = (V4*)this; const V4* s = (const V4*)&o; const V4 x = s[0], y = s[1], z = s[2]; d[0] = x; d[1] = y; d[2] = z; } };'%fld)
  F.append('struct V3 { %s void operator=(const V3& o) { V4* d = (V4*)this; const V4* s = (const V4*)&o; const V4 x = vec_ld(0, s), y = vec_ld(16, s), z = vec_ld(32, s); vec_st(x, 0, d); vec_st(y, 16, d); vec_st(z, 32, d); } };'%fld)
import re
J=[(b.replace(o,f),i) for i,f in enumerate(F)]; print(len(J)); ev(J,out='hp/hy6',top=6)
s=open(S+'/hp/hy6.cpp').read(); print(s[s.index('struct V3'):][:260]); raw(s,n=0,m=30)
