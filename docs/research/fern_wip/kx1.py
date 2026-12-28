from hv1 import *; import itertools
s=open(S+'/hp/kt4.cpp').read(); init('00d802f0',s); J=[]
h0=re.search(r'extern V4 hh_ .*?return .*?; \}',s)[0]
o1=re.search(r'inline void ha\(W& r\) const \{.*?\}',s)[0]; c1=re.search(r'inline void ce\(W& r\) const \{.*?\}',s)[0]
HD='struct W; extern const W hw_ __asm__("lbl_0120e230"); extern W hw2_ __asm__("lbl_0120e230"); '
K=[('r.mul4(HW, x);','W x; x.OP; '),('r.mul4(x, HW);','W x; x.OP; '),('r.mul4(HW, r);','r.OP; '),('r.mul4(r, HW);','r.OP; ')]
i=s.index('ga(t, 0.0f, b);')+15; e=s.index('}\nfloat f_('); print(s[i:e])
XS=[s[i:e]]
for (a,k),(b,k2),hw,sw in itertools.product(enumerate(K),enumerate(K),('hw_','hw2_','hr_'),range(3)):
  ha='inline void ha(W& r) const { '+k[1].replace('OP','sub(b, a)')+k[0]+' }'; ce='inline void ce(W& r) const { '+k2[1].replace('OP','add(a, b)')+k2[0]+' }'
  t=s.replace(o1,ha.replace('HW',hw)).replace(c1,ce.replace('HW',hw)).replace(h0,'extern V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }')
  t=t.replace('struct Aa {','extern const W hw_ __asm__("lbl_0120e230"); extern W hw2_ __asm__("lbl_0120e230"); static const W& hr_ = hw_;\nstruct Aa {',1)
  if sw==1: t=t.replace('W h; b.ha(h); W c; b.ce(c);','W h, c; b.ha(h); b.ce(c);')
  if sw==2: t=t.replace('W h; b.ha(h); W c; b.ce(c);','W c, h; b.ha(h); b.ce(c);')
  J.append((t,(a,b,hw,sw)))
print(len(J)); ev(J,out='hp/kx1',top=6); raw(open(S+'/hp/kx1.cpp').read(),n=0,m=30)
