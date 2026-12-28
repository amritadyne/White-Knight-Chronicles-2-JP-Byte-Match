
import sys,os,re
from so import *
w=sys.argv[1]; S=os.environ['S']
def rd(a):
  f=S+'/best/so_%s.cpp'%a
  if not os.path.exists(f): f=S+'/hp/so_%s.cpp'%a
  L=open(f).read().split('\n'); pre=PM2.strip().split('\n')[-1][:60]
  j=[k for k,l in enumerate(L) if l.startswith(pre)][-1]+1
  return '\n'.join(l for l in L[j:] if not l.startswith('// as'))
def rp(t,a,b,n=1):
  assert a in t,a
  return t.replace(a,b,n)
A={'1':('00dbef98','_Z3sgxRK2BoS1_RK2InR2Pc'),'2':('00dc0448','_ZN2Ag2gcERK2BoS2_RK2InR2Pc')}[w]
T=rd(A[0])
T=rp(T,'Pc() : eo(3.40282002e38f) {}','<PK>'); T=rp(T,'virtual ~Pc() {} };','<PD0> };')
T=rp(T,'void rs() { h.a = 0; w4_(h.c.n) = 3.40282002e38f; eo = 3.40282002e38f; } Cc() { rs(); } virtual void ad(const Cpt& c);','<RSB> <CK> virtual void ad(const Cpt& c); <CD>')
T=rp(T,'{ Pc* const xp = &x; gcp(a, b, in, *xp); }','<GC>')
 

a='Cc x; <GC> if (x.h.a) {'; k=T.index(a); e=T.index("} } } tm(\"lt\"); }",k) if "} } } tm(\"lt\"); }" in T[k:] else -1

T=T[:k]+'<BY> '+T[e+2:]
CH='tm("Stchildren"); <SF>'
O=dict(SF=['sfl(a, b, in, c);'],BY=[
 'Cc x; <GC> if (x.h.a) { const Sh* const s = b.s; if (!(w4_(x.h.c.n) > s->md)) { CH } else { Cpt h; h.c = x.h.c; h.a = &a; h.b = &b; c.ad(h); } }',
 'Cc x; <GC> if (x.dh()) { const Sh* const s = b.s; if (!(x.gd() > s->md)) { CH } else { Cpt h; h.c = x.h.c; h.a = &a; h.b = &b; c.ad(h); } }',
 'Cc x; <GC> if (x.dh()) { const Sh* const s = b.s; const Cpt& q = x.gh(); if (!(w4_((W&)q.c.n) > s->md)) { CH } else { Cpt h; h.c = q.c; h.a = &a; h.b = &b; c.ad(h); } }',
 'Cc x; <GC> if (x.dh()) { const Sh* const s = b.s; const Cpt& q = x.gh(); if (w4_((W&)q.c.n) > s->md) { Cpt h; h.c = q.c; h.a = &a; h.b = &b; c.ad(h); } else { CH } }',
 'Cc x; <GC> if (x.dh()) { const Sh* const s = b.s; if (w4_(x.h.c.n) > s->md) { Cpt h; h.c = x.h.c; h.a = &a; h.b = &b; c.ad(h); } else { CH } }',
 'Cc x; <GC> if (x.dh()) { const Sh* const s = b.s; if (w4_(x.h.c.n) > s->md) { Cpt h; h.c = x.h.c; h.a = &a; h.b = &b; c.ad(h); goto e_; } CH } e_:;',
 'Cc x; <GC> if (x.dh()) { const Sh* const s = b.s; if (!(w4_(x.h.c.n) > s->md)) { CH } else { Cpt h(x.h); h.a = &a; h.b = &b; c.ad(h); } }',
 'Cc x; <GC> if (x.dh()) { const Sh* const s = b.s; if (!(w4_(x.h.c.n) > s->md)) { CH } else { ho(x, a, b, c); } }',
 'gcz(a, b, in, c);',
 ],PK=['Pc() : eo(3.40282002e38f) {}','Pc() { eo = 3.40282002e38f; }','Pc() { rz(); } void rz() { eo = 3.40282002e38f; }'],PD0=['virtual ~Pc() {}'],
 RSB=['void rs() { h.a = 0; w4_(h.c.n) = 3.40282002e38f; eo = 3.40282002e38f; }','void rs() { eo = 3.40282002e38f; h.a = 0; w4_(h.c.n) = 3.40282002e38f; }','virtual void rs() { h.a = 0; w4_(h.c.n) = 3.40282002e38f; eo = 3.40282002e38f; }','void rs() { w4_(h.c.n) = 3.40282002e38f; h.a = 0; eo = 3.40282002e38f; }','void rs() { h.a = 0; w4_(h.c.n) = 3.40282002e38f; Pc::eo = 3.40282002e38f; }'],
 CK=['Cc() { rs(); }','Cc() { Cc::rs(); }'],CD=['','virtual ~Cc() {}'],
 GC=['gcp(a, b, in, x);','{ Pc* const xp = &x; gcp(a, b, in, *xp); }','{ Pc& xp = x; gcp(a, b, in, xp); }','gcp(a, b, in, static_cast<Pc&>(x));'])
O['BY']=[x.replace('CH',CH) for x in O['BY']]
T=rp(T,'<CD>','<CD> bool dh() const { return h.a != 0; } const Cpt& gh() const { return h; } float gd() const { return w4_((W&)h.c.n); } ')
k=T.index('static inline void core(') if w=='1' else T.index('inline void Ag::') if 'inline void Ag::' in T else T.index('void Ag::')
T=T[:k]+'static inline void ho(const Cc& x, const Bo& a, const Bo& b, Pc& c) { Cpt h; h.c = x.h.c; h.a = &a; h.b = &b; c.ad(h); }\n'+T[k:]
O['BY']=O['BY'][:-1]; O['PK']=O['PK'][:1]; O['CK']=O['CK'][:1]
solve(A[0],A[1],T,**O)
