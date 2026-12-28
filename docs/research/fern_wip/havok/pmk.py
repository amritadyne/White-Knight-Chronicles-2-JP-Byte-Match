# shared option lists for vector drafts: KD (kinds of half/one), IQ (isq forms); use with s containing hx, ox, iq0
hx='extern const float hf_[4] __asm__("lbl_0120e230"); static inline V4 half_() { return *(const V4*)hf_; }'; ox='static inline V4 one_() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }'
_h=[hx,'extern const V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }','extern V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }','static inline V4 half_() { const V4 z = {0.5f,0.5f,0.5f,0.5f}; return z; }']
_o=[ox,'extern const float of_[4] __asm__("lbl_0120e1d0"); static inline V4 one_() { return *(const V4*)of_; }','extern const V4 oo_ __asm__("lbl_0120e1d0"); static inline V4 one_() { return oo_; }','extern V4 oo_ __asm__("lbl_0120e1d0"); static inline V4 one_() { return oo_; }']
KD=[(h,o) for h in _h for o in _o]
import re
from pm import PM2
iq0=re.search(r'static inline V4 isq\(V4 l\) \{.*?\n',PM2)[0]
IQ=[iq0,iq0.replace('isq(V4 l)','isq(const V4& l)')]+['static inline V4 isq(%s l) { const V4 z = ZERO(); const V4 r = vec_rsqrte(l); %sconst V4 rr = vec_madd(r, r, z); const V4 h = vec_madd(r, half_(), z); const V4 e = vec_madd(vec_nmsub(l, rr, one_()), h, r); return vec_sel(e, z, %s); }\n'%(p,'const vector bool int m = vec_cmpeq(z, l); ' if q else '','m' if q else 'vec_cmpeq(z, l)') for p in ('V4','const V4&') for q in (0,1)]
def kinds(s,kd,iq): return s.replace(hx,kd[0]).replace(ox,kd[1]).replace(iq0,iq)
