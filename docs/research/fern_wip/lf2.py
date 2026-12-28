from hv1 import *; from pm import PM2 as A; A=A.replace('inline void setf(','inline void rec(const W& d) { const float &a_ = d.at(0), &b_ = d.at(1), &c_ = d.at(2); setf(1.0f / a_, 1.0f / b_, 1.0f / c_); } inline void setf(',1); import itertools,random
s=A+'''static inline V4 kq() { KQ }
struct Q { u32 z[8]; W m_32, m_48, m_64, m_80, m_96, m_112, m_128, m_144; void f(const W& a, const W& b, const W& c); };
static inline void am(W& o, const W& a, const W& b, float f) { AM }
static inline void cl(W& o) { CL }
static inline float rc(const float& f) { return 1.0f / f; }
static inline void ms(W& o, float f) { o.mul(o, f); }
void Q::f(const W& a, const W& b, const W& c) { m_112 = a; m_128 = b; m_144 = c; BD }
// as ._ZN1Q1fERK1WS2_S2_ 00e89540
'''
init('00e89540',re.sub(r'\b(KQ|AM|CL|BD)\b','',s))
OP=[['const V4 z = {0,0,0,0}; return z;'],['o.q = vec_add(a.q, vec_madd(b.q, sp(f), ZERO()));','W t; t.mul(b, f); o.add(a, t);','const V4 t = vec_madd(b.q, sp(f), ZERO()); o.q = vec_add(a.q, t);'],
['const V4 x_ = vec_sel(o.q, ZERO(), kw); o.q = x_;','o.q = vec_sel(o.q, ZERO(), *(const U4*)kwf_);','o.q = vec_sel(o.q, ZERO(), kwc_);'],
['m_64 = a; W d; d.sub(m_48, m_32); am(m_80, m_64, d, 0.0625f); ','W& x = m_64; W& y = m_80; x = a; W d; d.sub(m_48, m_32); am(y, x, d, 0.0625f); ','m_64 = a; W d; d.sub(m_48, m_32); d.mul(d, 1.0f); am(m_80, m_64, d, 0.0625f); '],
['W i; i.setf(1.0f / d.at(0), 1.0f / d.at(1), 1.0f / d.at(2)); ','const float x_ = 1.0f / d.at(0), y_ = 1.0f / d.at(1), z_ = 1.0f / d.at(2); W i; i.setf(x_, y_, z_); ','const float &a_ = d.at(0), &b_ = d.at(1), &c_ = d.at(2); W i; i.setf(1.0f / a_, 1.0f / b_, 1.0f / c_); ','const float* p_ = &d.at(0); const float &a_ = p_[0], &b_ = p_[1], &c_ = p_[2]; W i; i.setf(1.0f / a_, 1.0f / b_, 1.0f / c_); ','W i; i.setf(rc(d.at(0)), rc(d.at(1)), rc(d.at(2))); ','const float &a_ = d.at(0), &b_ = d.at(1), &c_ = d.at(2); const float y_ = 1.0f / b_, z_ = 1.0f / c_, x_ = 1.0f / a_; W i; i.setf(x_, y_, z_); ','W i; { const float &a_ = d.at(0), &b_ = d.at(1), &c_ = d.at(2); const float x_ = 1.0f / a_, y_ = 1.0f / b_, z_ = 1.0f / c_; i.setf(x_, y_, z_); } ','W i; i.rec(d); ','W i; i.at(0) = 1.0f / d.at(0); i.at(1) = 1.0f / d.at(1); i.at(2) = 1.0f / d.at(2); ((int&)i.at(3)) = 0; '],
['m_96.mul(i, 16.0f); cl(m_96); ','ms(i, 16.0f); m_96 = i; cl(m_96); ','W& w = m_96; w.mul(i, 16.0f); cl(w); ','W j; j.mul(i, 16.0f); m_96 = j; cl(m_96); '],
['cl(m_64); cl(m_80); ','W& x1 = m_64; W& y1 = m_80; cl(x1); cl(y1); ']]
def mk(x):
  o=[OP[i][x[i]] for i in range(7)]
  t=s.replace('{ KQ }','{ '+o[0]+' }').replace('{ AM }','{ '+o[1]+' }').replace('{ CL }','{ '+o[2]+' }').replace('c; BD','c; '+''.join(o[3:]))
  return t.replace('static inline V4 kq()','extern const float kwf_[4] __asm__("lbl_01221330"); extern const U4 kwc_ __asm__("lbl_01221330"); static inline V4 kq()')
X=list(itertools.product(*map(lambda o:range(len(o)),OP)))
R=ev([(mk(x),x) for x in X],out='hp/lf1',top=5); raw(open(S+'/hp/lf1.cpp').read(),n=0,m=60)
