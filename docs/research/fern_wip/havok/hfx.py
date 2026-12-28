"""hfx.py ADDR FILE: try the 0.5 / 1.0 vectors as const/non-const extern, literal, vec_ld (pm.py drafts)."""
from hv1 import *; import itertools
def run(a,f,sec=0):
  s=open(f).read(); init(a,s); Y0=gmk.Y
  k_=re.search(r'extern (?:const )?(?:V4|float) h[hf]_(?:\[4\])? __asm__\("lbl_0120e230"\); static inline V4 half_\(\) \{.*?\}',s); s=s.replace(k_[0],'extern V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }')
  h0q=h0='extern V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }'; o0=re.search(r'static inline V4 one_\(\) \{.*?\}',s)[0].split('\n')[0]
  o0='static inline V4 one_() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }'; assert h0 in s or 1
  H=[h0,h0.replace('extern V4','extern const V4'),'static inline V4 half_() { const V4 z = {0.5f,0.5f,0.5f,0.5f}; return z; }',h0.replace('return hh_','return vec_ld(0, &hh_)'),h0.replace('V4 hh_','HV4_ hh_').replace('return hh_','return hh_.q').replace('extern','struct HV4_ { V4 q; }; extern const',1),'static const V4 hh_ = {0.5f,0.5f,0.5f,0.5f}; static inline V4 half_() { return hh_; }']
  H+=['extern const float hf_[4] __asm__("lbl_0120e230"); static inline V4 half_() { return *(const V4*)hf_; }','struct W; extern const float hf_[4] __asm__("lbl_0120e230"); static inline V4 half_() { return ((const UF*)hf_)->q; }']
  union_=1
  OO=[o0,'extern const float of_[4] __asm__("lbl_0120e1d0"); static inline V4 one_() { return *(const V4*)of_; }','extern V4 oo1_ __asm__("lbl_0120e1d0"); static inline V4 one_() { return oo1_; }','extern const V4 oo1_ __asm__("lbl_0120e1d0"); static inline V4 one_() { return oo1_; }','extern const V4 oo1_ __asm__("lbl_0120e1d0"); static inline V4 one_() { return vec_ld(0, &oo1_); }','static const V4 oo1_ = {1.0f,1.0f,1.0f,1.0f}; static inline V4 one_() { return oo1_; }']
  if 'union UF' in s and s.index('union UF')>s.find('half_()'): H=H[:-1]
  J=[(s.replace(h0,h).replace(o0,o),(i,j)) for (i,h),(j,o) in itertools.product(enumerate(H),enumerate(OO))]
  ev(J,out='hp/hfx_'+a,top=4); raw(open(S+'/hp/hfx_%s.cpp'%a).read(),n=0,m=30)
if __name__=='__main__': run(*sys.argv[1:3])
