from hv1 import *; import itertools
s=open(S+'/hp/kt2.cpp').read(); init('00d802f0',s); J=[]
i=s.index('ga(t, 0.0f, b);')+15; e=s.index('}\nfloat f_('); print(s[i:e])
XS=['((u32*)&h)[I] ^= ((const u32*)&d)[I] & 0x80000000;','((UF&)h).i[I] ^= ((const UF&)d).i[I] & 0x80000000;','csg(h.at(I), d.at(I));','csg2(&h.at(I), &d.at(I));']
H='static inline void csg(float& a, const float& b) { *(u32*)&a ^= *(const u32*)&b & 0x80000000; } static inline void csg2(float* a, const float* b) { *(u32*)a ^= *(const u32*)b & 0x80000000; }\n'
CE=['W c; b.ce(c); ','W c; c.add(b.a, b.b); c.q = vec_madd(half_(), c.q, ZERO()); ','W c; c.add(b.a, b.b); muls(c, half_(), c); ','W c; c.q = vec_madd(half_(), vec_add(b.a.q, b.b.q), ZERO()); ']
HA=['W h; b.ha(h); ','W h; h.sub(b.b, b.a); h.q = vec_madd(half_(), h.q, ZERO()); ','W h; h.q = vec_madd(half_(), vec_sub(b.b.q, b.a.q), ZERO()); ']
CP=['','W h2 = h; ','const W dd = d; ']
O=['HXC','HCX','CHX','sHXC']
E=['W p; p.add(h, c); return p.dot3(d);','W p; p.add(h, c); return d.dot3(p);','W p; p.add(c, h); return p.dot3(d);','h.add(h, c); return h.dot3(d);','c.add(h, c); return c.dot3(d);']
for (a,x),(b,c),(d,h),(f,o),(g,z),l in itertools.product(enumerate(XS),enumerate(CE[:2]+CE[3:]),enumerate(HA),enumerate(O[:3]),enumerate(E),range(2)):
  xs=('for (int i = 0; i < 4; i++) { '+x.replace('[I]','[i]').replace('(I)','(i)')+' } ') if l else ' '.join(x.replace('[I]','[%d]'%k).replace('(I)','(%d)'%k) for k in range(4))+' '
  q={'H':h,'C':c,'X':xs}
  J.append((s[:i].replace('struct SH {',H+'struct SH {',1)+' '+''.join(q[k] for k in o)+z+s[e:],(a,b,d,f,g,l)))
print(len(J)); ev(J,out='hp/kt3',top=6); raw(open(S+'/hp/kt3.cpp').read(),n=0,m=45)
print('-----'); J2=[j for j in J if j[1][3]==0 and j[1][4]!=1]; ev(J2,out='hp/kt3b',top=6); raw(open(S+'/hp/kt3b.cpp').read(),n=0,m=60)
