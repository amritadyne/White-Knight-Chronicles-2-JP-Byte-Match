from hv1 import *; import itertools
s=open(S+'/hp/kn3.cpp').read(); init('00f03e80',s); J=[]
o='hkV& w = m_48;'; assert o in s
W=[o,'Q* q_ = this; hkV* p_ = q_ ? &q_->m_48 : 0; hkV& w = *p_;','hkV* p_ = &m_0; for (int k = 0; k < 3; k++) p_++; hkV& w = *p_;','hkV* p_ = &m_0; p_++; p_++; p_++; hkV& w = *p_;','int k = 3; hkV& w = (&m_0)[k];','hkV* p_ = &m_0; if (p_) p_ += 3; hkV& w = *p_;','hkV* p_ = 0; if (this) p_ = &m_48; hkV& w = *p_;','P2& pp = *(P2*)this; hkV& w = pp.y.x[1];','hkV& w = ((hkV(*)[2])this)[1][1];','hkV& w = *g3(this);','hkV& w = *(hkV*)((char*)this + 48);','hkV& w = *(hkV*)((unsigned)this + 48);','hkV& w = *(hkV*)((unsigned long long)(unsigned)this + 48);','DD* dd = (DD*)this; BB* bb = dd; hkV& w = bb->x;','hkV& w = *g4(&m_0, 3);','hkV& w = *g5(&m_0, 3);','register hkV* p_ __asm__("r10") = (hkV*)this; p_ += 3; hkV& w = *p_;']
X='struct P1 { hkV x[2]; }; struct P2 { P1 x, y; };\nstruct AA { hkV a[3]; }; struct BB { hkV x; }; struct DD : AA, BB {};\nstatic inline hkV* g3(Q* q) { hkV* p = &q->m_0; p = p + 3; return p; } static inline hkV* g4(hkV* p, int n) { while (n--) p++; return p; } static inline hkV* g5(hkV* p, int n) { do { p++; } while (--n); return p; }\n'
j=s.index('void Q::f('); t=s[:j]+X+s[j:]
i0=s.index('hkV& w = m_48;'); en=s.index('}\n// as'); T=t[t.index(o)+len(o):t.index('}\n// as')]
print(T)
TT=[T]
for a,w in enumerate(W): J.append((t.replace(o,w),('w',a)))
# methods on the member
for b,k in enumerate(['w.ml(r, s2);','ml2(w, r, s2);','ml3(&w, r, s2);']):
  for c,n in enumerate(['w.ng();','ng2(w);','if (((float*)&r)[3] < 0.0f) w.q = vec_sub(ZERO(), w.q);']):
    y=' const V4 s2 = vec_splat(t2.q, 0); '+k+(' if (((float*)&r)[3] < 0.0f) '+n if c<2 else ' '+n)+' '
    for a,w in enumerate(['m_48','q_->m_48','(&m_0)[3]']):
      J.append((t.replace(o,'Q* q_ = this;').replace(T,re.sub(r'\bw\b(?!\()',w,y)).replace('struct hkV { V4 q;','struct hkV { V4 q; inline void ml(const hkV& a, V4 s); inline void ng();',1).replace(X,X+'inline void hkV::ml(const hkV& a, V4 s) { q = vec_madd(a.q, s, ZERO()); } inline void hkV::ng() { q = vec_sub(ZERO(), q); } static inline void ml2(hkV& o, const hkV& a, V4 s) { o.q = vec_madd(a.q, s, ZERO()); } static inline void ml3(hkV* o, const hkV& a, V4 s) { o->q = vec_madd(a.q, s, ZERO()); } static inline void ng2(hkV& o) { o.q = vec_sub(ZERO(), o.q); }\n'),('m',b,c,a)))
ev(J,out='hp/kn4',top=6); raw(open(S+'/hp/kn4.cpp').read(),n=0,m=50)
