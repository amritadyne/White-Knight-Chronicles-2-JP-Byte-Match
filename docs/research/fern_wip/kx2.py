from hv1 import *; import itertools
s=open(S+'/hp/kx1.cpp').read(); init('00d802f0',s); J=[]
d0='extern const W hw_ __asm__("lbl_0120e230"); extern W hw2_ __asm__("lbl_0120e230"); static const W& hr_ = hw_;'; assert d0 in s
N='__asm__("lbl_0120e230")'
D={'fl':'extern const float hf_[4] %s;|(*(const W*)hf_)'%N,'fln':'extern float hf_[4] %s;|(*(const W*)hf_)'%N,'flu':'extern const float hf_[] %s;|(*(const W*)hf_)'%N,'u':'extern const u32 hf_[4] %s;|(*(const W*)hf_)'%N,'wa':'extern const W hf_[] %s;|hf_[0]'%N,'wan':'extern W hf_[] %s;|hf_[0]'%N,'ch':'extern const char hf_[] %s;|(*(const W*)hf_)'%N,'vo':'extern const W hf_ %s; static inline const W& hg_() { return *(const W*)(const void*)&hf_; }|hg_()'%N,'ptr':'extern const W hf_ %s; static inline const W* hg_() { return &hf_; }|(*hg_())'%N,'lc':'extern const W hf_ %s;|LC'%N,'q4':'struct Q4 { float f[4]; }; extern const Q4 hf_ %s;|(*(const W*)&hf_)'%N,'q4n':'struct Q4 { float f[4]; }; extern Q4 hf_ %s;|(*(const W*)&hf_)'%N,'inc':'struct Inc; extern const Inc hf_ %s;|((const W&)hf_)'%N,'inn':'struct Inc; extern Inc hf_ %s;|((const W&)hf_)'%N,'fn':'extern const W hf_ %s; static inline const W& hg_() { const W* p = &hf_; return *p; }|hg_()'%N,'ul':'extern const W hf_ %s;|(*(const W*)(unsigned long)&hf_)'%N}
for k,v in D.items():
  d,u=v.split('|')
  for m in range(3):
    t=s.replace(d0,d)
    if m==1: t=t.replace('r.mul4(hr_, x)','r.q = vec_madd(hr_.q, x.q, ZERO())')
    if m==2: t=t.replace('r.mul4(hr_, x)','r.mul4(x, hr_)')
    if u=='LC': t=t.replace('W h; b.ha(h)','const W& hr_ = hf_; W h; b.ha(h, hr_)').replace('b.ce(c)','b.ce(c, hr_)').replace('void ha(W& r)','void ha(W& r, const W& hr_)').replace('void ce(W& r)','void ce(W& r, const W& hr_)')
    else: t=t.replace('hr_',u)
    J.append((t,(k,m)))
print(len(J)); ev(J,out='hp/kx2',top=8); raw(open(S+'/hp/kx2.cpp').read(),n=0,m=30)
