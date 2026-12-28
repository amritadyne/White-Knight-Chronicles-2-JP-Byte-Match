import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n903 import *
B=(1,1,1,0,0,1,0,0); O2=OPN.replace('XS_MY2','XS_MY2 2')
VV={'0':rp(),
'opa':rp(('static Bs<E>& asn_(Bs<E>* t,','static Bs<E>& asn_(Bs<E>* const& t_,')) if 0 else rp(),
'a1':rp(('struct Pt {','static inline Bs<E>& as1(Bs<E>& t, const Bs<E>& s) { return asn_(&t, s, 0, (u32)-1); }\nstruct Pt {'),('asn_(&sg, p->ns(), 0, (u32)-1)','as1(sg, p->ns())'),('asn_(&sg, p->ps(), 0, (u32)-1)','as1(sg, p->ps())')),
'a2':rp(('struct Pt {','static inline Bs<E>& as1(Bs<E>& t, const Bs<E>& s) { if (&t != &s) asn_(&t, s, 0, (u32)-1); return t; }\nstruct Pt {'),('asn_(&sg, p->ns(), 0, (u32)-1)','as1(sg, p->ns())'),('asn_(&sg, p->ps(), 0, (u32)-1)','as1(sg, p->ps())')),
'an':rp(('const Bs<E>& s, u32 o, u32 n) __asm__("fn_00bce330")','const Bs<E>& s, u32 o, const u32 n) __asm__("fn_00bce330")')),
'np':rp(('struct Pt {','static const u32 npos_ = (u32)-1;\nstruct Pt {'),('sg, p->ns(), 0, (u32)-1','sg, p->ns(), 0, npos_'),('sg, p->ps(), 0, (u32)-1','sg, p->ps(), 0, npos_')),
}
# iterator forms of put and rep
RT={'0':rp(),'r1':rp(('static Oi_A rep(','Oi_A rep('),('static Oi_A put(','Oi_A put('),('ITP, u32 n) {','ITP, u32 n) const {'),('Oi_A rep(Oi_A d, E c, u32 n) {','Oi_A rep(Oi_A d, E c, u32 n) const {'))}
SG={'0':rp(),'a':rp(("if (0 < sg.size()) d","if (sg.size() != 0) d")),'b':rp(("*d++ = fill;","*d = fill, ++d;")),'c':rp(("*d++ = fill;","{ *d = fill; ++d; }")),'d':rp(("*d++ = fill;","d = rep(d, fill, 1);")),'e':rp(("*d++ = fill;","d = fill;")),'f':rp(("*d++ = p->dp()","*d = p->dp(), ++d"))}
CO={'0':rp(),'w2':rp(('({ const u32& a_ = (u32)io.width(); a_ <= n; })','(u32)io.width() <= n')),'w3':rp(('({ const u32& a_ = (u32)io.width(); a_ <= n; })','!(n < (u32)io.width())')),'w4':rp(('io.width() <= 0 || ({ const u32& a_ = (u32)io.width(); a_ <= n; }) ? 0','io.width() <= 0 || ({ const u32& a_ = n; (u32)io.width() <= a_; }) ? 0'))}
if __name__=='__main__':
  J=[]
  for a in VV:
   for b in RT: J.append((mk(B,O2,ap(VV[a],RT[b])),a+b))
  for a in SG: J.append((mk(B,O2,SG[a]),'s'+a))
  for a in CO: J.append((mk(B,O2,CO[a]),'c'+a))
  r=run(NA,YR,J,['-O2']); print([x[:2] for x in r][:40]); open(S+'/w_pm.cpp','w').write(J[r[0][2]][0])
