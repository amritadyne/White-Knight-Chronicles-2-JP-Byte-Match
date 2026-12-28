from hv1 import *; import itertools
s=open(S+'/hp/kt3.cpp').read(); init('00d802f0',s); J=[]
o1='inline void ha(W& r) const { r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO()); }'; assert o1 in s
h0='extern V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }'; assert h0 in s
HH=[h0,h0.replace('return hh_;','return vec_ld(0, &hh_);'),h0.replace('extern V4','extern volatile V4')]
HA=[o1,o1.replace('r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO());','vec_st(vec_madd(half_(), vec_sub(b.q, a.q), ZERO()), 0, &r.q);'),o1.replace('r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO());','r.sub(b, a); r.q = vec_madd(half_(), r.q, ZERO());')]
c0='inline void ce(W& r) const { r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); }'; assert c0 in s
CE=[c0,c0.replace('r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO());','r.add(a, b); r.q = vec_madd(half_(), r.q, ZERO());'),c0.replace('r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO());','vec_st(vec_madd(half_(), vec_add(a.q, b.q), ZERO()), 0, &r.q);')]
i=s.index('b.ha(h)'); 
for (a,h),(b,x),(c,y) in itertools.product(enumerate(HH),enumerate(HA),enumerate(CE)): J.append((s.replace(h0,h).replace(o1,x).replace(c0,y),(a,b,c)))
ev(J,out='hp/kt4',top=6); raw(open(S+'/hp/kt4.cpp').read(),n=0,m=60)
